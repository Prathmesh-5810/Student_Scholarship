"""
FRIYEN Backend - Main FastAPI Application
Financial Rights Intelligence for Youth Empowerment Navigator

A Tamil Nadu scholarship decision engine powered by Claude API.
Exposes REST endpoints for frontend applications to connect from any device on any network.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
import logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="FRIYEN Backend",
    description="Financial Rights Intelligence for Youth Empowerment Navigator - Tamil Nadu Scholarship Decision Engine",
    version="1.0.0",
)

# CORS Configuration
# Wide open for development. Lock down with ALLOWED_ORIGINS env var for production.
allowed_origins = os.getenv("ALLOWED_ORIGINS", "*").split(",")
allowed_origins = [origin.strip() for origin in allowed_origins]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logger.info(f"CORS configured for origins: {allowed_origins}")

# Import and register routers
from routers import chat_router, session_router, health_router

app.include_router(chat_router)
app.include_router(session_router)
app.include_router(health_router)

logger.info("All routers registered successfully")


@app.on_event("startup")
async def startup_event():
    """Run on application startup."""
    logger.info("🎓 FRIYEN Backend starting up...")
    logger.info("📍 Checking environment configuration...")

    # Validate API key
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        logger.warning("⚠️  ANTHROPIC_API_KEY not set. Claude API calls will fail.")
    else:
        logger.info("✅ ANTHROPIC_API_KEY is configured")

    # Check dataset status
    from data import get_dataset_status
    dataset_status = get_dataset_status()
    if dataset_status.get("dataset_active"):
        logger.info(f"✅ CSV Dataset Active")
        logger.info(f"   - Schemes: {dataset_status.get('schemes_rows')} rows")
        logger.info(f"   - Students: {dataset_status.get('student_rows')} rows")
    else:
        logger.info("⚠️  CSV Dataset not active. Using hardcoded rules.")
        logger.info("   - 6 schemes loaded from hardcoded rules")

    # Load scheme information
    from engine import get_all_hardcoded_schemes
    schemes = get_all_hardcoded_schemes()
    logger.info(f"📚 Loaded {len(schemes)} schemes: {', '.join(schemes.keys())}")

    logger.info("🚀 FRIYEN Backend is ready!")


@app.on_event("shutdown")
async def shutdown_event():
    """Run on application shutdown."""
    logger.info("🛑 FRIYEN Backend shutting down...")


@app.get("/")
async def root():
    """Root endpoint - API documentation."""
    return {
        "name": "FRIYEN Backend",
        "description": "Financial Rights Intelligence for Youth Empowerment Navigator",
        "version": "1.0.0",
        "documentation": "/docs",
        "endpoints": {
            "health": "GET /api/health",
            "chat": "POST /api/chat",
            "session_new": "POST /api/session/new",
            "session_get": "GET /api/session/{session_id}",
            "session_delete": "DELETE /api/session/{session_id}",
        }
    }


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", 8000))
    env = os.getenv("FRIYEN_ENV", "development")

    logger.info(f"Starting FRIYEN Backend on port {port} ({env} mode)")
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=(env == "development"),
        log_level="info"
    )
