#!/usr/bin/env python3
"""
Тестовый скрипт для проверки работы бота EMDR
"""

import sys
import os

def test_imports():
    """Проверка импортов"""
    print("🔍 Проверка импортов...")

    try:
        import asyncio
        print("✅ asyncio - OK")
    except ImportError:
        print("❌ asyncio - НЕТ")
        return False

    try:
        from aiogram import Bot, Dispatcher
        print("✅ aiogram - OK")
    except ImportError:
        print("❌ aiogram - НЕТ")
        return False

    try:
        from dotenv import load_dotenv
        print("✅ python-dotenv - OK")
    except ImportError:
        print("⚠️ python-dotenv - НЕТ (не критично)")

    return True

def test_config():
    """Проверка конфигурации"""
    print("\n🔍 Проверка конфигурации...")

    try:
        from config import BOT_TOKEN, EMDR_COURSE_URL
        if BOT_TOKEN and len(BOT_TOKEN) > 10:
            print(f"✅ BOT_TOKEN - OK (длина: {len(BOT_TOKEN)})")
        else:
            print("❌ BOT_TOKEN - НЕКОРРЕКТНЫЙ")
            return False

        if EMDR_COURSE_URL:
            print(f"✅ EMDR_COURSE_URL - OK ({EMDR_COURSE_URL})")
        else:
            print("❌ EMDR_COURSE_URL - НЕТ")
            return False

        return True
    except Exception as e:
        print(f"❌ Ошибка загрузки config: {e}")
        return False

def test_handlers():
    """Проверка обработчиков"""
    print("\n🔍 Проверка обработчиков...")

    try:
        from handlers import router
        print("✅ handlers - OK")
        return True
    except Exception as e:
        print(f"❌ Ошибка загрузки handlers: {e}")
        return False

async def test_bot_connection():
    """Проверка подключения к Telegram API"""
    print("\n🔍 Проверка подключения к Telegram...")

    try:
        from config import BOT_TOKEN
        from aiogram import Bot

        bot = Bot(token=BOT_TOKEN)
        me = await bot.get_me()

        print(f"✅ Бот подключен: @{me.username} (ID: {me.id})")
        await bot.session.close()
        return True
    except Exception as e:
        print(f"❌ Ошибка подключения к Telegram: {e}")
        return False

async def main():
    """Основная функция тестирования"""
    print("🤖 Тестирование EMDR Sales Bot")
    print("=" * 50)

    # Проверка импортов
    if not test_imports():
        print("\n❌ Критическая ошибка импортов!")
        return

    # Проверка конфигурации
    if not test_config():
        print("\n❌ Критическая ошибка конфигурации!")
        return

    # Проверка обработчиков
    if not test_handlers():
        print("\n❌ Критическая ошибка обработчиков!")
        return

    # Проверка подключения
    if not await test_bot_connection():
        print("\n❌ Критическая ошибка подключения!")
        return

    print("\n🎉 Все проверки пройдены успешно!")
    print("🚀 Бот готов к запуску!")
    print("\nДля запуска выполните: python main.py")

if __name__ == '__main__':
    asyncio.run(main())
