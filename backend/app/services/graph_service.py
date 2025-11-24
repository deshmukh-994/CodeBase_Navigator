from typing import Iterable

from ..models.schemas import GraphOverview, GraphNode, GraphEdge
from ..utils.logging_utils import get_logger

logger = get_logger()


class GraphService:
    @staticmethod
    def overview(nodes: Iterable[GraphNode], edges: Iterable[GraphEdge]) -> GraphOverview:
        # In a fuller implementation this might filter or enrich data.
        logger.info("Building graph overview with %d nodes and %d edges", len(list(nodes)), len(list(edges)))
        return GraphOverview(nodes=list(nodes), edges=list(edges))
