from __future__ import annotations

from typing import List, Optional, Dict, Any
from pydantic import BaseModel


class AnalyzeRequest(BaseModel):
    path: str


class RepoSummary(BaseModel):
    total_files: int
    total_functions: int
    average_complexity: float
    legacy_functions: int


class FunctionInfo(BaseModel):
    file_path: str
    name: str
    lineno: int
    end_lineno: int
    num_lines: int
    complexity: int
    is_legacy: bool
    summary: str
    missing_imports: List[str] = []
    has_dead_code: bool = False


class GraphNode(BaseModel):
    id: str
    label: str
    file_path: str
    complexity: int
    legacy_score: float


class GraphEdge(BaseModel):
    source: str
    target: str
    kind: str = "calls"


class AnalysisResult(BaseModel):
    repo_summary: RepoSummary
    functions: List[FunctionInfo]
    graph_nodes: List[GraphNode]
    graph_edges: List[GraphEdge]


class BugLocalizationRequest(BaseModel):
    stack_trace: str
    repo_path: Optional[str] = None


class BugLocation(BaseModel):
    file_path: str
    function_name: str
    score: float
    reason: str


class RefactorRequest(BaseModel):
    repo_path: str
    dry_run: bool = True


class RefactorCandidate(BaseModel):
    file_path: str
    function_name: str
    num_lines: int
    complexity: int
    reasons: List[str]


class RefactorPlan(BaseModel):
    branch_name: str
    candidates: List[RefactorCandidate]
    notes: List[str]
    suggested_commands: List[str]


class TraceSpan(BaseModel):
    span_id: str
    parent_id: Optional[str] = None
    name: str
    duration_ms: float
    service: str
    attributes: Dict[str, Any]


class TraceResponse(BaseModel):
    traces: List[TraceSpan]


class GraphOverview(BaseModel):
    nodes: List[GraphNode]
    edges: List[GraphEdge]
