import os
from typing import List

from ..models.schemas import (
    AnalysisResult,
    RepoSummary,
    FunctionInfo,
    GraphNode,
    GraphEdge,
)
from ..utils.ast_utils import analyze_python_file
from ..utils.repo_utils import normalize_repo_path
from ..utils.logging_utils import get_logger

logger = get_logger()


class AnalysisService:
    @staticmethod
    def analyze_repo(path: str) -> AnalysisResult:
        root = normalize_repo_path(path)
        if not os.path.isdir(root):
            raise ValueError(f"Not a directory: {root}")

        functions: List[FunctionInfo] = []
        nodes: List[GraphNode] = []
        edges: List[GraphEdge] = []
        total_files = 0

        for dirpath, _, filenames in os.walk(root):
            for name in filenames:
                if not name.endswith(".py"):
                    continue
                total_files += 1
                file_path = os.path.join(dirpath, name)
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        source = f.read()
                except OSError:
                    logger.warning("Failed to read %s", file_path)
                    continue
                try:
                    fns, nds, egs = analyze_python_file(file_path, source)
                except SyntaxError:
                    logger.warning("Skipping file with syntax error: %s", file_path)
                    continue
                functions.extend(fns)
                nodes.extend(nds)
                edges.extend(egs)

        avg_complexity = (
            sum(f.complexity for f in functions) / len(functions) if functions else 0.0
        )
        legacy_count = sum(1 for f in functions if f.is_legacy)

        summary = RepoSummary(
            total_files=total_files,
            total_functions=len(functions),
            average_complexity=round(avg_complexity, 2),
            legacy_functions=legacy_count,
        )
        return AnalysisResult(
            repo_summary=summary,
            functions=functions,
            graph_nodes=nodes,
            graph_edges=edges,
        )
