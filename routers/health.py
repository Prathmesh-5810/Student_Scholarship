"""
/api/health endpoint for backend status.
"""

from fastapi import APIRouter
import logging

from models.request import HealthResponse
from data import get_dataset_status
from engine import get_all_hardcoded_schemes
from ml import get_rl_status

router = APIRouter(prefix="/api", tags=["health"])
logger = logging.getLogger(__name__)


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """
    Health check endpoint.
    Frontend polls this to confirm backend is reachable.
    """

    try:
        dataset_status = get_dataset_status()
        schemes = get_all_hardcoded_schemes()
        ml_status = get_rl_status()

        return HealthResponse(
            status="ok",
            friyen="online",
            dataset_active=dataset_status.get("dataset_active", False),
            schemes_loaded=len(schemes),
            dataset_source=dataset_status.get("dataset_source", "hardcoded_rules"),
            ml_layers_active=ml_status.get("model_trained", False),
            version="1.0.0"
        )

    except Exception as e:
        logger.error(f"Health check error: {str(e)}")
        return HealthResponse(
            status="error",
            friyen="offline",
            dataset_active=False,
            schemes_loaded=0,
            dataset_source="error",
            ml_layers_active=False,
            version="1.0.0"
        )
