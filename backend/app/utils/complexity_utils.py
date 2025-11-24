import ast


def estimate_complexity(node: ast.AST) -> int:
    """Very small cyclomatic complexity heuristic."""
    score = 1
    for child in ast.walk(node):
        if isinstance(child, (ast.If, ast.For, ast.While, ast.Try, ast.With, ast.BoolOp)):
            score += 1
    return score
