def build_legacy_report(records: list[dict]) -> str:
    lines = []
    for rec in records:
        line = f"{rec.get('id','?')},{rec.get('value','0')}"
        lines.append(line)
    return "\n".join(lines)
