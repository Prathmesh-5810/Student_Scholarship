"""
Pydantic request and response models for API endpoints.
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class ChatRequest(BaseModel):
    """Request body for /api/chat endpoint."""
    message: str = Field(..., description="The user's message")
    session_id: str = Field(..., description="Session ID")
    conversation_history: List[Dict[str, str]] = Field(default_factory=list, description="Previous messages")


class ChatResponse(BaseModel):
    """Response body for /api/chat endpoint."""
    reply: str = Field(..., description="FRIYEN's response text")
    session_id: str = Field(..., description="Session ID")
    phase: str = Field(..., description="Current phase: INTAKE, PROFILING, REPORT, RECALCULATION, ERROR")
    report: Optional[Dict[str, Any]] = Field(None, description="Structured FRIYEN_REPORT if available")
    dataset_active: bool = Field(False, description="Whether CSV dataset is loaded")
    conversation_history: List[Dict[str, str]] = Field(default_factory=list)


class SessionCreateResponse(BaseModel):
    """Response body for /api/session/new endpoint."""
    session_id: str = Field(..., description="Unique session ID")
    created_at: str = Field(..., description="Timestamp when session was created")
    dataset_active: bool = Field(False, description="Whether CSV dataset is loaded")


class SessionGetResponse(BaseModel):
    """Response body for /api/session/{session_id} endpoint."""
    session_id: str
    created_at: str
    phase: str
    student_profile: Dict[str, Any]
    conversation_history: List[Dict[str, str]]
    dataset_active: bool


class HealthResponse(BaseModel):
    """Response body for /api/health endpoint."""
    status: str = Field("ok", description="Status: ok or error")
    friyen: str = Field("online", description="FRIYEN status")
    dataset_active: bool = Field(False, description="Whether CSV dataset is loaded")
    schemes_loaded: int = Field(6, description="Number of schemes available")
    dataset_source: str = Field("hardcoded_rules", description="Source of schemes: hardcoded_rules or csv_dataset")
    ml_layers_active: bool = Field(False, description="Whether ML layers are active")
    version: str = Field("1.0.0", description="Backend version")


class DataUploadResponse(BaseModel):
    """Response body for /api/data/upload endpoint."""
    success: bool
    type: str = Field(..., description="Type of data: schemes or students")
    rows_loaded: int
    headers_valid: bool
    dataset_active: bool
    message: str


class FRIYENReportScheme(BaseModel):
    """Single scheme in a FRIYEN report."""
    scheme_name: str
    benefit_value: float
    benefit_type: str
    official_go: str
    qualification_reason: str


class FRIYENReportConflict(BaseModel):
    """Conflict resolution entry in FRIYEN report."""
    dropped_scheme: str
    dropped_value: float
    blocked_by: str
    go_reference: str
    reason: str


class FRIYENReportOpportunity(BaseModel):
    """Opportunity entry in FRIYEN report."""
    scheme_name: str
    potential_value: float
    missing_document: str
    how_to_obtain: str


class FRIYENReport(BaseModel):
    """Complete FRIYEN structured report."""
    phase: str = "REPORT"
    profile_summary: str
    guaranteed_bundle: List[FRIYENReportScheme]
    total_guaranteed: float
    opportunity_ledger: List[FRIYENReportOpportunity]
    conflicts_resolved: List[FRIYENReportConflict]
    next_steps: List[str]
    documents_required: List[str]
