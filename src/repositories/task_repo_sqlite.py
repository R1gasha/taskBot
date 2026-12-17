from infrastructure.config import DB_NAME
from domain.models.task import Task
from domain.interface.interface_repo import ITaskRepository
import asyncio, aiosqlite
from typing import List

class SQLiteTaskRepository(ITaskRepository):
    async def add(self, user_id: int, task_text: str) -> None:
        async with aiosqlite.connect(DB_NAME) as db:
            await db.execute("PRAGMA foreign_keys = ON")
            await db.execute(
                "INSERT OR IGNORE INTO users (user_id, timer) VALUES (?, ?)", (user_id, 0)
            )
            await db.execute(
                "INSERT INTO tasks (user_id, task) VALUES (?, ?)",
                (user_id, task_text)
            )
            await db.commit()

    async def get_all(self, user_id: int) -> List[Task]:
        async with aiosqlite.connect(DB_NAME) as db:
            cursor = await db.execute(
                "SELECT id, user_id, task, created_at FROM tasks WHERE user_id = ? ORDER BY created_at",
                (user_id,)
            )
            rows = await cursor.fetchall()
            return [Task(id=r[0], user_id=r[1], task=r[2], created_at=r[3]) for r in rows]

    async def delete_by_id(self, task_id: int) -> bool:
        async with aiosqlite.connect(DB_NAME) as db:
            cursor = await db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            await db.commit()
            return cursor.rowcount > 0

    async def clear_all(self, user_id: int) -> None:
        async with aiosqlite.connect(DB_NAME) as db:
            await db.execute("DELETE FROM tasks WHERE user_id = ?", (user_id,))
            await db.commit()