"""Analysis endpoints."""

from fastapi import APIRouter

from app.schemas.analysis import Analysis
from app.schemas.response import Response

router = APIRouter()


@router.post("/", response_model=Response)
async def analyze_code(payload: Analysis):
    """
    Accept code submission and return analysis response.
    """

    return Response(
        submission_id=payload.submission_id,
        status="pending",
        message="Analysis request received successfully",
        complexity=None,
    )