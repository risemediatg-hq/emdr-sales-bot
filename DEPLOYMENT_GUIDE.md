# 🚀 Развертывание бота 24/7

## Вариант 1: Railway (Рекомендуемый - БЕСПЛАТНО)

Railway - это современная платформа для развертывания приложений с щедрым бесплатным тарифом.

### Шаг 1: Регистрация
1. Перейдите на [railway.app](https://railway.app)
2. Зарегистрируйтесь с помощью GitHub аккаунта

### Шаг 2: Создание проекта
1. Нажмите **"New Project"**
2. Выберите **"Deploy from GitHub repo"**
3. Подключите ваш GitHub аккаунт
4. Выберите репозиторий с ботом

### Шаг 3: Настройка переменных окружения
В панели управления Railway:
1. Перейдите в **"Variables"** вашего проекта
2. Добавьте переменную:
   - **Name:** `BOT_TOKEN`
   - **Value:** `ваш_токен_бота` (из @BotFather)
3. Добавьте опционально:
   - **Name:** `ADMIN_ID`
   - **Value:** `ваш_telegram_id`

### Шаг 4: Развертывание
1. Railway автоматически обнаружит `railway.json` и `requirements.txt`
2. Бот автоматически запустится после развертывания
3. В логах вы увидите "✅ Бот инициализирован и готов к работе!"

### Шаг 5: Проверка работы
- Напишите вашему боту `/start` в Telegram
- Если бот отвечает - развертывание успешно!

---

## Вариант 2: Render (Бесплатно)

Render - аналог Railway с бесплатным тарифом.

### Шаг 1: Регистрация
1. Перейдите на [render.com](https://render.com)
2. Зарегистрируйтесь (есть бесплатный тариф)

### Шаг 2: Создание Web Service
1. Нажмите **"New +"** → **"Web Service"**
2. Подключите GitHub репозиторий
3. Настройте:
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python main.py`

### Шаг 3: Переменные окружения
В настройках сервиса добавьте:
- `BOT_TOKEN` = ваш токен бота
- `ADMIN_ID` = ваш telegram ID (опционально)

### Шаг 4: Развертывание
- Render автоматически запустит бот
- Мониторьте логи в панели управления

---

## Вариант 3: VPS Server (Для продвинутых)

Если нужен полный контроль - используйте VPS.

### Рекомендуемые провайдеры:
- **Hetzner Cloud** (~3€/месяц) - самый дешевый
- **DigitalOcean** (~5€/месяц) - надежный
- **Vultr** (~2.5€/месяц) - бюджетный

### Шаг 1: Создание VPS
1. Зарегистрируйтесь у провайдера
2. Создайте VPS с Ubuntu 22.04
3. Подключитесь по SSH

### Шаг 2: Установка зависимостей
```bash
# Обновление системы
sudo apt update && sudo apt upgrade -y

# Установка Python и pip
sudo apt install python3 python3-pip -y

# Установка git
sudo apt install git -y
```

### Шаг 3: Клонирование и настройка бота
```bash
# Клонируйте репозиторий
git clone ваш_репозиторий_url
cd папка_с_ботом

# Установите зависимости
pip3 install -r requirements.txt

# Создайте .env файл
nano .env
```

В `.env` файле:
```
BOT_TOKEN=ваш_токен_бота
ADMIN_ID=ваш_telegram_id
```

### Шаг 4: Создание сервиса systemd
```bash
sudo nano /etc/systemd/system/emdr-bot.service
```

Содержимое файла:
```ini
[Unit]
Description=EMDR Sales Bot
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/папка_с_ботом
ExecStart=/usr/bin/python3 main.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

### Шаг 5: Запуск сервиса
```bash
# Перезагрузка systemd
sudo systemctl daemon-reload

# Включение автозапуска
sudo systemctl enable emdr-bot

# Запуск бота
sudo systemctl start emdr-bot

# Проверка статуса
sudo systemctl status emdr-bot
```

### Шаг 6: Мониторинг
```bash
# Просмотр логов
sudo journalctl -u emdr-bot -f

# Перезапуск бота
sudo systemctl restart emdr-bot
```

---

## 🔧 Дополнительные настройки

### Автоматические бэкапы (для VPS)
```bash
# Создайте скрипт бэкапа
sudo nano /usr/local/bin/backup-bot.sh
```

Содержимое:
```bash
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
tar -czf /home/ubuntu/bot_backup_$DATE.tar.gz /home/ubuntu/папка_с_ботом/applications_db.json /home/ubuntu/папка_с_ботом/bot.log
```

```bash
# Сделайте исполняемым
sudo chmod +x /usr/local/bin/backup-bot.sh

# Добавьте в cron (ежедневно в 2:00)
sudo crontab -e
# Добавьте строку:
0 2 * * * /usr/local/bin/backup-bot.sh
```

### Мониторинг работы бота
Для Railway/Render - логи доступны в панели управления.

Для VPS добавьте health check:
```bash
# Проверка каждые 5 минут
*/5 * * * * /usr/bin/python3 /home/ubuntu/папка_с_ботом/health_check.py
```

---

## 🆘 Устранение проблем

### Бот не запускается
1. Проверьте BOT_TOKEN в переменных окружения
2. Проверьте логи развертывания
3. Убедитесь что requirements.txt корректный

### Бот не отвечает в Telegram
1. Проверьте токен в @BotFather
2. Проверьте логи на ошибки подключения
3. Убедитесь что бот не заблокирован

### Проблемы с VPS
```bash
# Перезапуск сервиса
sudo systemctl restart emdr-bot

# Просмотр детальных логов
sudo journalctl -u emdr-bot --no-pager -n 50
```

---

## 💰 Стоимость обслуживания

| Платформа | Бесплатный лимит | Стоимость после |
|-----------|------------------|-----------------|
| Railway | 512MB RAM, 1GB storage | ~5$/месяц |
| Render | 750 часов/месяц | ~7$/месяц |
| Hetzner | - | ~3€/месяц |
| DigitalOcean | - | ~5$/месяц |

**Рекомендация:** Начните с Railway - просто и бесплатно для большинства ботов продаж.
