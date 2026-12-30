import asyncio 
from config import TOKEN
from aiogram import Bot, Dispatcher
from app.handlers import router

dp = Dispatcher()

async def main():
    dp.include_router(router)
    bot = Bot(token=TOKEN)
    print("bot start")
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("EXIT")