# repositories/base.py
from abc import ABC, abstractmethod
from typing import List, Optional
from domain.models.task import Task

class ITaskRepository(ABC):
    @abstractmethod
    async def add(self, user_id: int, task_text: str) -> None:
        """Добавить задачу."""
        pass

    @abstractmethod
    async def get_all(self, user_id: int) -> List[Task]:
        """Получить все задачи пользователя."""
        pass

    @abstractmethod
    async def delete_by_id(self, task_id: int) -> bool:
        """Удалить задачу по ID. Вернуть True, если удалена."""
        pass

    @abstractmethod
    async def clear_all(self, user_id: int) -> None:
        """Удалить все задачи пользователя."""
        pass