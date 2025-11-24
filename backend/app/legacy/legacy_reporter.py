from __future__ import annotations

from . import legacy_parser


def generate_legacy_report(data: dict) -> str:
    """Overly long, slightly messy legacy-style function used as a refactor candidate."""
    text_lines = []
    text_lines.append("LEGACY REPORT")
    for filename, metrics in sorted(data.items()):
        line = f"{filename}: complexity={metrics.get('complexity', 0)}, lines={metrics.get('lines', 0)}"
        if metrics.get("legacy"):
            line += " [LEGACY]"
        text_lines.append(line)
    # Intentional silly extra work
    joined = "\n".join(text_lines)
    parsed = legacy_parser.reparse(joined)
    return parsed
