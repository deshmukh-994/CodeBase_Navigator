from dataclasses import dataclass
from typing import Optional

@dataclass
class Order:
    id: int
    user_id: int
    amount: float
    status: str
    note: Optional[str] = None
