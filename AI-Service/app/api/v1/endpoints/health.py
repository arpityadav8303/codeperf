"""Health endpoint."""
from fastapi import FastAPI
from fastapi import APIRouter
router = APIRouter()
@router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "codeperf-ai",
    }