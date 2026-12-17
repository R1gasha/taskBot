from aiogram import Router, types
from aiogram.filters import Command
from infrastructure.database import *
from aiogram import F
import aiohttp
from infrastructure.config import HOST_METRIC, PORT_METRIC
from prometheus_client.parser import text_string_to_metric_families

# admin_id
ADMIN_IDS = {391912003}

def get_admin_handlers() -> Router:
    
    router = Router()
    router.message.filter(F.from_user.id.in_(ADMIN_IDS))

    @router.message(Command('metrics'))
    async def cmd_metrics(message: types.Message):
        if not HOST_METRIC or not PORT_METRIC:
            await message.answer('Ошибка получения метрик')
            return
        async with aiohttp.ClientSession() as session:
    	    async with session.get(f'http://{HOST_METRIC}:{PORT_METRIC}/metrics') as resp:
                if resp.status != 200:
                    await message.answer('Ошибка получения метрик')
                    return
                text = await resp.text()

        metrics = {
            'telemt_user_connections_current': 0,
            'telemt_user_unique_ips_current':0,
            'telemt_user_unique_ips_limit': 0,
            'telemt_user_unique_ips_utilization': 0,
        }

        target_user = 'hello'

        for family in text_string_to_metric_families(text):
            for sample in family.samples:
                if sample.labels.get('user') == target_user:
                    if sample.name in metrics:
                        metrics[sample.name] = sample.value

        res = (f"{key} - {value}" for key, value in metrics.items())

        await message.answer('\n'.join(res))

    @router.message(lambda message: message.sticker)
    async def cmd_admin(message: types.Message):
        print(message.sticker.file_id)
        await message.answer(message.sticker.file_id)

    @router.message(Command('admin_help'))
    async def cmd_admin(message: types.Message):
        text_ = """
        Полезнаю информация:
        - Инитком 201-27-97
        - Дубль В 221-91-91

        """
        await message.answer(text_)


    return router
