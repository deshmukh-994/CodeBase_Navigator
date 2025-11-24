_COUNTERS = {}

def increment(metric: str) -> None:
    _COUNTERS[metric] = _COUNTERS.get(metric, 0) + 1
