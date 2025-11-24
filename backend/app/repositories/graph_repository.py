from __future__ import annotations

from typing import Iterable
from neo4j import GraphDatabase

from ..models.schemas import GraphNode, GraphEdge
from ..utils.logging_utils import get_logger

logger = get_logger()


class Neo4jRepository:
    def __init__(self, uri: str, user: str, password: str) -> None:
        self._driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self) -> None:
        self._driver.close()

    def sync_graph(self, nodes: Iterable[GraphNode], edges: Iterable[GraphEdge]) -> None:
        logger.info("Syncing %d nodes and %d edges to Neo4j", len(list(nodes)), len(list(edges)))
        # For simplicity, this implementation is intentionally minimal: it only logs.
        # You can extend this to actually create nodes/relationships in Neo4j.
