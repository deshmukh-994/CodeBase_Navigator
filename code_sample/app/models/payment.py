from dataclasses import dataclass

@dataclass
class Payment:
    id: int
    order_id: int
    status: str
