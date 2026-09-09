"""
In-memory session store.
Manages conversation sessions and student profiles.
"""

from datetime import datetime
import uuid
from typing import Optional, Dict, List


# Global session storage
_sessions = {}


def create_session() -> str:
    """Create a new session and return its ID."""
    session_id = str(uuid.uuid4())
    _sessions[session_id] = {
        "session_id": session_id,
        "created_at": datetime.utcnow().isoformat(),
        "conversation_history": [],
        "phase": "INTAKE",
        "student_profile": {},
        "current_bundle": None
    }
    return session_id


def get_session(session_id: str) -> Optional[Dict]:
    """Retrieve a session by ID."""
    return _sessions.get(session_id)


def update_session(session_id: str, updates: Dict) -> bool:
    """Update a session with new data."""
    if session_id not in _sessions:
        return False
    _sessions[session_id].update(updates)
    return True


def add_to_conversation_history(session_id: str, role: str, content: str) -> bool:
    """Add a message to the conversation history."""
    if session_id not in _sessions:
        return False
    _sessions[session_id]["conversation_history"].append({
        "role": role,
        "content": content
    })
    return True


def delete_session(session_id: str) -> bool:
    """Delete a session."""
    if session_id in _sessions:
        del _sessions[session_id]
        return True
    return False


def get_all_sessions() -> Dict:
    """Get all sessions (for debugging)."""
    return _sessions.copy()


def clear_all_sessions():
    """Clear all sessions (for testing)."""
    global _sessions
    _sessions = {}


def session_exists(session_id: str) -> bool:
    """Check if a session exists."""
    return session_id in _sessions
