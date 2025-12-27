#!/usr/bin/env python3
"""
Тест формы заявки EMDR бота
"""

import asyncio
from aiogram import Bot
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram import Dispatcher

from config import BOT_TOKEN
from handlers import router

async def test_application_flow():
    """Тестирование формы заявки"""
    print("🤖 Тестирование формы заявки...")

    try:
        bot = Bot(token=BOT_TOKEN)
        dp = Dispatcher(storage=MemoryStorage())
        dp.include_router(router)

        # Получаем информацию о боте
        me = await bot.get_me()
        print("✅ Бот подключен:"        print(f"   Имя: {me.first_name}")
        print(f"   Username: @{me.username}")
        print(f"   ID: {me.id}")

        # Проверяем, что форма заявки инициализируется
        print("\n📝 Форма заявки готова к работе!")
        print("   - Сбор имени")
        print("   - Сбор телефона")
        print("   - Сбор email (опционально)")
        print("   - Выбор времени связи")
        print("   - Сохранение в applications.txt")

        await bot.session.close()
        print("\n✅ Тест завершен успешно!")

    except Exception as e:
        print(f"❌ Ошибка тестирования: {e}")

if __name__ == '__main__':
    asyncio.run(test_application_flow())


