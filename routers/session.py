"""
/api/session endpoints for session management.
"""

from fastapi import APIRouter, HTTPException
import logging

from models.request import SessionCreateResponse, SessionGetResponse
from session import (
    create_session,
    get_session,
    delete_session,
    session_exists,
)
from data import get_dataset_status

router = APIRouter(prefix="/api/session", tags=["session"])
logger = logging.getLogger(__name__)


@router.post("/new", response_model=SessionCreateResponse)
async def create_new_session() -> SessionCreateResponse:
    """Create a new session and return its ID."""
    try:
        session_id = create_session()
        session = get_session(session_id)

        dataset_status = get_dataset_status()

        return SessionCreateResponse(
            session_id=session_id,
            created_at=session.get("created_at"),
            dataset_active=dataset_status.get("dataset_active", False)
        )
    except Exception as e:
        logger.error(f"Error creating session: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to create session")


@router.get("/{session_id}", response_model=SessionGetResponse)
async def get_session_state(session_id: str) -> SessionGetResponse:
    """Get the current state of a session."""
    if not session_exists(session_id):
        raise HTTPException(status_code=404, detail="Session not found")

    session = get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    dataset_status = get_dataset_status()

    return SessionGetResponse(
        session_id=session.get("session_id"),
        created_at=session.get("created_at"),
        phase=session.get("phase", "INTAKE"),
        student_profile=session.get("student_profile", {}),
        conversation_history=session.get("conversation_history", []),
        dataset_active=dataset_status.get("dataset_active", False)
    )


@router.delete("/{session_id}")
async def delete_session_endpoint(session_id: str):
    """Delete a session."""
    if not session_exists(session_id):
        raise HTTPException(status_code=404, detail="Session not found")

    try:
        delete_session(session_id)
        return {"message": "Session deleted successfully", "session_id": session_id}
    except Exception as e:
        logger.error(f"Error deleting session: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to delete session")
