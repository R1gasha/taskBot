from datetime import datetime
from dataclasses import dataclass

@dataclass
class Task:
    id: int | None = None
    user_id: int
    task: str
    created_at: datetime | None = None