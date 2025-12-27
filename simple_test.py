#!/usr/bin/env python3
"""
Простой тест подключения к Telegram API
"""

import asyncio
from aiogram import Bot

async def test_bot():
    # Токен из вашего файла
    TOKEN = "8569735456:AAFY9EorGt55JK-loTzI-qT2OPCUhSaeQB8"

    print("🤖 Тестирование подключения к Telegram...")

    try:
        bot = Bot(token=TOKEN)
        me = await bot.get_me()

        print("✅ УСПЕХ!"        print(f"📱 Имя бота: {me.first_name}")
        print(f"👤 Username: @{me.username}")
        print(f"🆔 ID: {me.id}")
        print(f"📝 Описание: {me.description or 'Нет описания'}")

        await bot.session.close()

    except Exception as e:
        print(f"❌ ОШИБКА: {e}")
        print("Проверьте токен бота!")

if __name__ == '__main__':
    asyncio.run(test_bot())
