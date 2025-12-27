#!/usr/bin/env python3
"""
Тест отправки уведомления о заявке
"""

import asyncio
from aiogram import Bot
from config import BOT_TOKEN, ADMIN_CHAT_ID
from handlers import notify_admin

async def test_notification():
    """Тестирование отправки уведомления"""
    print("🔔 Тестирование отправки уведомления о заявке...")

    try:
        # Создаем бота
        bot = Bot(token=BOT_TOKEN)

        # Тестовые данные
        test_name = "Тестовое Имя"
        test_phone = "+7 999 123-45-67"
        test_email = "test@example.com"
        test_time = "Утро (9:00-12:00)"

        print(f"📱 Отправка уведомления на Chat ID: {ADMIN_CHAT_ID}")
        print(f"👤 Тестовые данные: {test_name}, {test_phone}")

        # Отправляем уведомление
        await notify_admin(bot, test_name, test_phone, test_email, test_time)

        print("✅ Уведомление отправлено успешно!")
        print("📱 Проверьте личные сообщения в Telegram @TatianaThuret")

        await bot.session.close()

    except Exception as e:
        print(f"❌ Ошибка отправки уведомления: {e}")
        print("💡 Возможные причины:")
        print("   - Неверный BOT_TOKEN")
        print("   - Неверный ADMIN_CHAT_ID")
        print("   - Бот не имеет доступа к чату")

if __name__ == '__main__':
    asyncio.run(test_notification())
