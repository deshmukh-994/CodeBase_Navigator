from __future__ import annotations

from ..utils.logging_utils import get_logger

logger = get_logger()


class GitRepository:
    """Thin wrapper that returns suggested git commands instead of executing them."""

    @staticmethod
    def build_refactor_commands(branch_name: str) -> list[str]:
        cmds = [
            f"git checkout -b {branch_name}",
            "git add .",
            f"git commit -m 'Apply automatic refactor plan {branch_name}'",
            "git push --set-upstream origin {branch_name}",
            "# Open a PR in your Git hosting provider.",
        ]
        logger.info("Generated refactor commands: %s", cmds)
        return cmds
