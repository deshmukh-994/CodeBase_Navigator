import os
import re
from typing import List

from ..models.schemas import BugLocalizationRequest, BugLocation
from ..services.analysis_service import AnalysisService

TRACE_RE = re.compile(
    r'File \"(?P<file>.+?)\", line (?P<line>\d+), in (?P<func>[\w_]+)'
)


class BugService:
    @staticmethod
    def localize(req: BugLocalizationRequest) -> List[BugLocation]:
        matches = list(TRACE_RE.finditer(req.stack_trace))
        if not matches:
            return []

        analysis = None
        if req.repo_path:
            analysis = AnalysisService.analyze_repo(req.repo_path)

        results: List[BugLocation] = []
        for idx, m in enumerate(matches):
            file_path = m.group("file")
            func_name = m.group("func")
            score = 1.0 if idx == len(matches) - 1 else 0.6

            reason = "Derived from traceback frame."
            if analysis is not None:
                candidates = [
                    fn
                    for fn in analysis.functions
                    if fn.name == func_name or os.path.basename(fn.file_path) == os.path.basename(file_path)
                ]
                if candidates:
                    best = max(candidates, key=lambda f: (f.complexity, f.num_lines))
                    file_path = best.file_path
                    func_name = best.name
                    score = min(1.0, score + 0.2)
                    reason = "Matched traceback frame with repository analysis; selected complex function."

            results.append(
                BugLocation(
                    file_path=file_path,
                    function_name=func_name,
                    score=round(score, 3),
                    reason=reason,
                )
            )

        results.sort(key=lambda b: b.score, reverse=True)
        return results
