"""
/api/chat endpoint for FRIYEN messaging.
"""

from fastapi import APIRouter, HTTPException
import logging
from typing import Optional

from models.request import ChatRequest, ChatResponse
from agent import FRIYENAgent
from session import (
    create_session,
    get_session,
    update_session,
    add_to_conversation_history,
    session_exists,
)
from data import get_dataset_status
from engine import (
    get_all_hardcoded_schemes,
    get_default_conflict_graph,
    get_default_optimizer,
    get_default_detector,
)

router = APIRouter(prefix="/api", tags=["chat"])

logger = logging.getLogger(__name__)

# Constants
MAX_HISTORY_TURNS = 50  # Prevent unbounded conversation history growth


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Primary chat endpoint.
    Handles user messages and returns FRIYEN's response.
    """

    # Validate session
    if not session_exists(request.session_id):
        raise HTTPException(status_code=404, detail="Session not found")

    session = get_session(request.session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    try:
        # Create fresh agent instance per request (thread safety)
        agent = FRIYENAgent()

        # Get conversation history from session (use provided history or session history)
        conv_history = request.conversation_history or session.get("conversation_history", [])

        # Trim history to prevent unbounded growth and token limit issues
        if len(conv_history) > MAX_HISTORY_TURNS:
            logger.warning(f"Conversation history exceeds {MAX_HISTORY_TURNS} turns. Trimming to most recent.")
            conv_history = conv_history[-MAX_HISTORY_TURNS:]

        # Call Claude API with FRIYEN system prompt
        reply, phase, updated_history = agent.chat(request.message, conv_history)

        # Update session with new history and phase
        update_session(request.session_id, {
            "conversation_history": updated_history,
            "phase": phase
        })

        # Extract report if present
        report = agent.extract_report_from_reply(reply) if "<FRIYEN_REPORT>" in reply else None

        # Clean reply text
        clean_reply = agent.clean_reply_for_frontend(reply)

        # Get dataset status
        dataset_status = get_dataset_status()

        return ChatResponse(
            reply=clean_reply,
            session_id=request.session_id,
            phase=phase,
            report=report,
            dataset_active=dataset_status.get("dataset_active", False),
            conversation_history=updated_history
        )

    except ValueError as e:
        logger.error(f"Chat error (API key missing): {str(e)}")
        raise HTTPException(status_code=500, detail="Claude API not configured. Set ANTHROPIC_API_KEY.")
    except Exception as e:
        logger.error(f"Chat error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")
