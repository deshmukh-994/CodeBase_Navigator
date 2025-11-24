from fastapi import APIRouter, HTTPException

from ..models.schemas import AnalyzeRequest, AnalysisResult, BugLocalizationRequest, BugLocation
from ..services.analysis_service import AnalysisService
from ..services.bug_service import BugService

router = APIRouter()
analysis_service = AnalysisService()
bug_service = BugService()


@router.post("/analyze", response_model=AnalysisResult)
def analyze(req: AnalyzeRequest) -> AnalysisResult:
    try:
        return analysis_service.analyze_repo(req.path)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/bug_localize", response_model=list[BugLocation])
def bug_localize(req: BugLocalizationRequest) -> list[BugLocation]:
    return bug_service.localize(req)
