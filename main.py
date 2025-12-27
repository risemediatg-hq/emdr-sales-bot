import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

try:
    from config import BOT_TOKEN
    print("✅ Конфигурация загружена успешно")
    print(f"🔑 Токен бота: {BOT_TOKEN[:10]}...")
except Exception as e:
    print(f"❌ Ошибка загрузки конфигурации: {e}")
    sys.exit(1)

try:
    from handlers import router, set_bot
    print("✅ Обработчики загружены успешно")
except Exception as e:
    print(f"❌ Ошибка загрузки обработчиков: {e}")
    sys.exit(1)

async def main():
    """Основная функция запуска бота"""

    # Настройка логирования
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('bot.log'),
            logging.StreamHandler()
        ]
    )

    logger = logging.getLogger(__name__)

    print("🚀 Запуск бота...")

    try:
        # Инициализация бота и диспетчера
        bot = Bot(token=BOT_TOKEN)
        dp = Dispatcher(storage=MemoryStorage())

        # Установка бота для обработчиков
        set_bot(bot)

        # Регистрация роутера с обработчиками
        dp.include_router(router)

        print("✅ Бот инициализирован и готов к работе!")
        print("📱 Найдите вашего бота в Telegram и напишите /start")
        print("🛑 Для остановки нажмите Ctrl+C")

        # Запуск polling
        await dp.start_polling(bot)
    except KeyboardInterrupt:
        print("\n🛑 Бот остановлен пользователем")
    except Exception as e:
        print(f"❌ Ошибка при запуске бота: {e}")
        logger.error(f"Ошибка при запуске бота: {e}")
    finally:
        print("👋 Завершение работы...")
        await bot.session.close()

if __name__ == '__main__':
    print("🤖 EMDR Sales Bot")
    print("=" * 50)
    asyncio.run(main())
