import ast
from typing import List, Tuple

from .complexity_utils import estimate_complexity
from ..models.schemas import FunctionInfo, GraphNode, GraphEdge


def analyze_python_file(path: str, source: str) -> Tuple[List[FunctionInfo], List[GraphNode], List[GraphEdge]]:
    tree = ast.parse(source, filename=path)
    functions: List[FunctionInfo] = []
    nodes: List[GraphNode] = []
    edges: List[GraphEdge] = []

    class Visitor(ast.NodeVisitor):
        def __init__(self) -> None:
            self.current_func: str | None = None

        def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
            prev = self.current_func
            self.current_func = node.name

            start = node.lineno
            end = getattr(node, "end_lineno", start)
            num_lines = max(1, end - start + 1)
            complexity = estimate_complexity(node)
            is_legacy = num_lines >= 80 or complexity >= 15

            fn_info = FunctionInfo(
                file_path=path,
                name=node.name,
                lineno=start,
                end_lineno=end,
                num_lines=num_lines,
                complexity=complexity,
                is_legacy=is_legacy,
                summary=f"{node.name} in {path} ({num_lines} lines, complexity {complexity})",
            )
            functions.append(fn_info)

            nodes.append(
                GraphNode(
                    id=f"{path}:{node.name}",
                    label=node.name,
                    file_path=path,
                    complexity=complexity,
                    legacy_score=1.0 if is_legacy else 0.0,
                )
            )

            self.generic_visit(node)
            self.current_func = prev

        def visit_Call(self, node: ast.Call) -> None:
            if self.current_func:
                callee = _callee_name(node.func)
                if callee:
                    edges.append(
                        GraphEdge(
                            source=f"{path}:{self.current_func}",
                            target=callee,
                            kind="calls",
                        )
                    )
            self.generic_visit(node)

    Visitor().visit(tree)
    return functions, nodes, edges


def _callee_name(node: ast.AST) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None
