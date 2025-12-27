#!/usr/bin/env python3
"""
Простая проверка здоровья бота.
Запускается по cron для мониторинга работы.
"""

import os
import sys
import logging
from datetime import datetime

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - HEALTH CHECK - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('health_check.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def check_bot_health():
    """Проверка здоровья бота"""
    try:
        # Проверка наличия необходимых файлов
        required_files = ['main.py', 'config.py', 'handlers.py', 'requirements.txt']
        for file in required_files:
            if not os.path.exists(file):
                logger.error(f"Файл {file} не найден!")
                return False

        # Проверка токена
        try:
            from config import BOT_TOKEN
            if not BOT_TOKEN or BOT_TOKEN == "ваш_токен_бота":
                logger.error("BOT_TOKEN не настроен!")
                return False
        except Exception as e:
            logger.error(f"Ошибка загрузки конфигурации: {e}")
            return False

        # Проверка логов бота
        if os.path.exists('bot.log'):
            # Проверяем, что лог обновлялся в последние 10 минут
            log_mtime = os.path.getmtime('bot.log')
            log_age = datetime.now().timestamp() - log_mtime

            if log_age > 600:  # 10 минут
                logger.warning("Лог бота не обновлялся более 10 минут")
                return False
        else:
            logger.warning("Файл bot.log не найден")

        logger.info("✅ Проверка здоровья пройдена успешно")
        return True

    except Exception as e:
        logger.error(f"Ошибка при проверке здоровья: {e}")
        return False

if __name__ == '__main__':
    success = check_bot_health()
    sys.exit(0 if success else 1)
