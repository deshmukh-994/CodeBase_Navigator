from fastapi import APIRouter, HTTPException

from ..models.schemas import RefactorRequest, RefactorPlan
from ..services.refactor_service import RefactorService

router = APIRouter()
service = RefactorService()


@router.post("/plan", response_model=RefactorPlan)
def build_plan(req: RefactorRequest) -> RefactorPlan:
    try:
        return service.build_plan(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
