import os
from config import DB_NAME
import asyncio, aiosqlite
from dotenv import load_dotenv

load_dotenv()

DB_NAME = os.getenv('DB_NAME')

class ItemManager:
    def __init__(self, table_name: str, item_column: str):
        self.table_name = table_name
        self.item_column = item_column

    async def add(self, user_id: int, item: str):
        async with aiosqlite.connect(DB_NAME) as db:
            await db.execute("PRAGMA foreign_keys = ON")
            await db.execute(
                f"INSERT OR IGNORE INTO users (user_id) VALUES (?)",
                (user_id,)
            )
            await db.execute(
                f"INSERT INTO {self.table_name} (user_id, {self.item_column}) VALUES (?, ?)",
                (user_id, item)
            )
            await db.commit()

    async def get_all(self, user_id: int):
        async with aiosqlite.connect(DB_NAME) as db:
            cursor = await db.execute(
                f"SELECT {self.item_column} FROM {self.table_name} WHERE user_id = ? ORDER BY created_at",
                (user_id,)
            )
            rows = await cursor.fetchall()
            return [row[0] for row in rows]

    async def delete(self, user_id: int, position: int):
        # получим все id записей пользователя, удалим по позиции (1-based)
        async with aiosqlite.connect(DB_NAME) as db:
            cursor = await db.execute(
                f"SELECT id FROM {self.table_name} WHERE user_id = ? ORDER BY created_at",
                (user_id,)
            )
            ids = [row[0] for row in await cursor.fetchall()]
            if 1 <= position <= len(ids):
                await db.execute(
                    f"DELETE FROM {self.table_name} WHERE id = ?",
                    (ids[position-1],)
                )
                await db.commit()
                return True
            return False

    async def clear(self, user_id: int):
        async with aiosqlite.connect(DB_NAME) as db:
            await db.execute(
                f"DELETE FROM {self.table_name} WHERE user_id = ?",
                (user_id,)
            )
            await db.commit()

#manager_table

tasks_manager = ItemManager("tasks", item_column="task")
#magnit_manager = ItemManager("magnit", item_column="link")



async def create_table_users(db):
    await db.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            timer INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

async def create_table_task(db):
    await db.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            task TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        )
    ''')

async def init_db():
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("PRAGMA foreign_keys = ON")
        await create_table_users(db)
        await create_table_task(db)
        await db.commit()
    
async def add_timer(user_id: int, number: int):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("PRAGMA foreign_keys = ON")
        await db.execute(
            "UPDATE users SET timer = ? where user_id = ?",
            (number, user_id)
        )
        await db.commit()

async def get_timer(user_id: int):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("PRAGMA foreign_keys = ON")
        cur = await db.execute(
            "SELECT timer FROM users WHERE user_id = (?)",
            (user_id,)
        )
        timer = await cur.fetchall()
        return timer[0]