import asyncio
import os
import logging

from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand
from app.handlers import router

from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('TOKEN')

bot = Bot(token=TOKEN)
dp = Dispatcher()
logging.basicConfig(level=logging.INFO)


async def main():
    dp.include_router(router)
    await bot.set_my_commands(
        [BotCommand(command='start', description='Приветствие'),
         BotCommand(command='menu', description='Главное меню')])
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info('EXIT')
