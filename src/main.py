from aiogram import Bot, Dispatcher, types
from aiogram.types import BotCommand, BotCommandScopeDefault, BotCommandScopeChat
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
import asyncio
from config import BOT_TOKEN
from remainder import reminder
from database import *
from handlers.admin import ADMIN_IDS
from repositories.task_repo_sqlite import SQLiteTaskRepository
from service.task_service import TaskService
from handlers.common import get_common_router
from handlers.admin import get_admin_handlers

async def setup_commands(bot: Bot):
    common_commands = [
        BotCommand(command="start", description="Информация"),
        BotCommand(command="add", description="Добавить задачу"),
        BotCommand(command="tasks", description="Список задач"),
        BotCommand(command="delete", description="Убрать задачу"),
        BotCommand(command="cat", description="Посмотреть на котика"),
        BotCommand(command="clear_task", description="Очистить все задачи")
    ]
    admin_ =  [
        BotCommand(command="metrics", description="Метрики прокси"),
        BotCommand(command="admin_help", description="Немного помочь"),
        BotCommand(command="timer", description="Частота напоминаний"),
    ]

    admin_commands = common_commands + admin_
    try:
        await bot.set_my_commands(common_commands, scope=BotCommandScopeDefault())
        print("Меню команд обновлено")
        for admin_id in ADMIN_IDS:
            await bot.set_my_commands(
                admin_commands,
                scope=BotCommandScopeChat(chat_id=admin_id)
            )
            print("Меню команд обновлено for admin")
    except Exception as e:
        print(f"Ошибка обновления команд: {e}")   
        

async def main():
    bot = Bot(BOT_TOKEN)
    dp = Dispatcher()

    task_repo = SQLiteTaskRepository()
    task_service = TaskService(task_repo)

    common_router = get_common_router(task_service)
    admin_router = get_admin_handlers()

    dp.include_router(common_router)
    dp.include_router(admin_router)
    
    print('Start')
    await init_db()
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())