_CACHE = {}

def get(key: str):
    return _CACHE.get(key)

def set(key: str, value):
    _CACHE[key] = value
