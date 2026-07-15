import asyncio
import logging
from aiogram import Bot, Dispatcher
from core.config import config
from handlers.start import router as start_router
from handlers.catalog import router as catalog_router
from handlers.create_service import router as create_service_router
from handlers.orders import router as orders_router
from handlers.chats import router as chats_router

logging.basicConfig(level=logging.INFO)

async def main():
    bot = Bot(token=config.bot_token)
    dp = Dispatcher()
    
    dp.include_router(create_service_router)
    dp.include_router(orders_router)
    dp.include_router(chats_router)
    dp.include_router(catalog_router)
    dp.include_router(start_router)
    
    print("🚀 Bot is starting...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
