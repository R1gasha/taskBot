from datetime import datetime
from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    user_id: int
    task: str
    created_at: datetime | None = None
    id: int | None = None