from fastapi import APIRouter

from ..models.schemas import GraphOverview
from ..services.analysis_service import AnalysisService
from ..services.graph_service import GraphService

router = APIRouter()


@router.get("/overview", response_model=GraphOverview)
def overview(path: str = "/app/sample_app") -> GraphOverview:
    analysis = AnalysisService.analyze_repo(path)
    return GraphService.overview(analysis.graph_nodes, analysis.graph_edges)
