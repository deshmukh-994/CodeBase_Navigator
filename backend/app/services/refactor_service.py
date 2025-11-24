from typing import List

from ..models.schemas import RefactorRequest, RefactorPlan, RefactorCandidate
from ..services.analysis_service import AnalysisService
from ..repositories.git_repository import GitRepository


class RefactorService:
    @staticmethod
    def build_plan(req: RefactorRequest) -> RefactorPlan:
        analysis = AnalysisService.analyze_repo(req.repo_path)
        candidates: List[RefactorCandidate] = []

        for fn in analysis.functions:
            reasons: List[str] = []
            if fn.num_lines > 80:
                reasons.append(f"Very long function ({fn.num_lines} lines).")
            if fn.complexity > 15:
                reasons.append(f"High cyclomatic complexity ({fn.complexity}).")
            if fn.is_legacy:
                reasons.append("Marked as legacy by heuristic.")
            if fn.has_dead_code:
                reasons.append("Contains potential dead code.")
            if fn.missing_imports:
                reasons.append(f"Missing imports: {', '.join(fn.missing_imports)}")
            if reasons:
                candidates.append(
                    RefactorCandidate(
                        file_path=fn.file_path,
                        function_name=fn.name,
                        num_lines=fn.num_lines,
                        complexity=fn.complexity,
                        reasons=reasons,
                    )
                )

        branch_name = "auto/refactor-plan"
        commands = GitRepository.build_refactor_commands(branch_name)

        notes = [
            "Plan identifies risky functions based on length, complexity, and legacy markers.",
            "Use the suggested git commands to create a refactor branch and open a PR.",
        ]

        return RefactorPlan(
            branch_name=branch_name,
            candidates=candidates,
            notes=notes,
            suggested_commands=commands,
        )
