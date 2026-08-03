# services/task_service.py
from domain.interface.interface_repo import ITaskRepository
from domain.models.task import Task

class TaskService:
    def __init__(self, task_repo: ITaskRepository):
        self.task_repo = task_repo

    async def add_task(self, user_id: int, text: str) -> None:
        if not text or not text.strip():
            raise ValueError("Задача не может быть пустой")
        await self.task_repo.add(user_id, text)

    async def get_all_tasks(self, user_id: int) -> list[Task]:
        return await self.task_repo.get_all(user_id)

    async def delete_task_by_index(self, user_id: int, index: int) -> bool:
        tasks = await self.task_repo.get_all(user_id)
        if 0 < index <= len(tasks):
            task_id = tasks[index - 1].id
            return await self.task_repo.delete_by_id(task_id)
        return False

    async def clear_all_tasks(self, user_id: int) -> None:
        await self.task_repo.clear_all(user_id)