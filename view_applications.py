#!/usr/bin/env python3
"""
Скрипт для просмотра базы данных заявок
"""

import json
import os
from datetime import datetime

def view_applications():
    """Просмотр всех заявок"""
    print("📋 БАЗА ДАННЫХ ЗАЯВОК EMDR БОТА")
    print("=" * 50)

    db_file = "applications_db.json"

    if not os.path.exists(db_file):
        print("❌ Файл базы данных не найден")
        return

    try:
        with open(db_file, "r", encoding="utf-8") as f:
            applications = json.load(f)

        if not applications:
            print("📭 Заявок пока нет")
            return

        print(f"📊 Всего заявок: {len(applications)}")
        print()

        for i, app in enumerate(applications, 1):
            print(f"📝 Заявка #{i}")
            print(f"   📅 Дата: {app['date']} {app['timestamp'].split()[-1]}")
            print(f"   👤 Имя: {app['name']}")
            print(f"   📱 Телефон: {app['phone']}")
            print(f"   📧 Email: {app['email']}")
            print(f"   ⏰ Время связи: {app['preferred_time']}")
            print(f"   📊 Статус: {app['status']}")
            print("-" * 30)

    except Exception as e:
        print(f"❌ Ошибка чтения базы данных: {e}")

def view_today_applications():
    """Просмотр заявок за сегодня"""
    print("📋 ЗАЯВКИ ЗА СЕГОДНЯ")
    print("=" * 30)

    db_file = "applications_db.json"
    today = datetime.now().strftime("%Y-%m-%d")

    if not os.path.exists(db_file):
        print("❌ Файл базы данных не найден")
        return

    try:
        with open(db_file, "r", encoding="utf-8") as f:
            applications = json.load(f)

        today_apps = [app for app in applications if app['date'] == today]

        if not today_apps:
            print("📭 Заявок за сегодня нет")
            return

        print(f"📊 Заявок сегодня: {len(today_apps)}")
        print()

        for i, app in enumerate(today_apps, 1):
            print(f"📝 Заявка #{i}")
            print(f"   🕐 Время: {app['timestamp'].split()[-1]}")
            print(f"   👤 Имя: {app['name']}")
            print(f"   📱 Телефон: {app['phone']}")
            print(f"   📧 Email: {app['email']}")
            print(f"   ⏰ Время связи: {app['preferred_time']}")
            print("-" * 30)

    except Exception as e:
        print(f"❌ Ошибка чтения базы данных: {e}")

if __name__ == '__main__':
    print("Выберите действие:")
    print("1 - Просмотреть все заявки")
    print("2 - Просмотреть заявки за сегодня")

    choice = input("Ваш выбор (1/2): ").strip()

    if choice == "1":
        view_applications()
    elif choice == "2":
        view_today_applications()
    else:
        print("❌ Неверный выбор")


