from fastapi import APIRouter

from ..models.schemas import TraceResponse
from ..services.tracing_service import TracingService

router = APIRouter()
service = TracingService()


@router.get("/recent", response_model=TraceResponse)
def recent_traces() -> TraceResponse:
    return service.recent_traces()
