from typing import Dict
from utils.logger import log_info

_USERS: Dict[int, Dict[str, str]] = {}
_COUNTER = 0

def create_user(name: str, email: str | None) -> Dict[str, str]:
    global _COUNTER
    _COUNTER += 1
    user = {"id": _COUNTER, "name": name, "email": email or "unknown@example.com"}
    _USERS[_COUNTER] = user
    log_info(f"Created user {user}")
    return user
