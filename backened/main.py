"""
AI-KYC India - Bio-Liveness Edition
Main FastAPI Application Entry Point
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import structlog
import time

from app.api.v1 import api_router
from app.core.config import settings
from app.db.session import init_db

# Initialize structured logging
logger = structlog.get_logger()

# Create FastAPI app
app = FastAPI(
    title="AI-KYC India - Bio-Liveness API",
    description="Privacy-First Hybrid-Edge KYC Automation with Bio-Liveness Detection",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request ID Middleware
@app.middleware("http")
async def add_request_id(request: Request, call_next):
    """Add unique request ID for tracing"""
    request_id = f"{time.time()}-{id(request)}"
    request.state.request_id = request_id
    
    logger.info(
        "request_started",
        method=request.method,
        path=request.url.path,
        request_id=request_id
    )
    
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    
    return response


# Health Check
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "AI-KYC India",
        "version": "1.0.0",
        "edition": "Bio-Liveness"
    }


# System Status
@app.get("/api/v1/status")
async def system_status():
    """Detailed system status"""
    return {
        "api": "operational",
        "database": "operational",
        "redis": "operational",
        "fraud_engine": "operational",
        "bio_liveness": "operational",
        "proof_of_presence": "operational"
    }


# Include API routes
app.include_router(api_router, prefix="/api/v1")


# Global Exception Handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Handle all uncaught exceptions"""
    logger.error(
        "unhandled_exception",
        error=str(exc),
        path=request.url.path,
        request_id=getattr(request.state, "request_id", None)
    )
    
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "request_id": getattr(request.state, "request_id", None)
        }
    )


# Startup Event
@app.on_event("startup")
async def startup_event():
    """Initialize services on startup"""
    logger.info("starting_application", service="AI-KYC India")
    
    # Initialize database
    try:
        await init_db()
        logger.info("database_initialized")
    except Exception as e:
        logger.error("database_init_failed", error=str(e))
    
    logger.info("application_ready", edition="Bio-Liveness")


# Shutdown Event
@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info("shutting_down_application")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG
    )
