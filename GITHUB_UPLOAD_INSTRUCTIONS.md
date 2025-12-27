# 📤 Загрузка бота на GitHub

## Шаг 1: Создание репозитория на GitHub

1. Перейдите на [github.com](https://github.com)
2. Нажмите **"New repository"** (зеленая кнопка)
3. **Repository name:** `emdr-sales-bot`
4. **Description:** `Telegram bot for EMDR therapy course sales`
5. **Public** - сделайте публичным
6. **НЕ добавляйте:**
   - ❌ README
   - ❌ .gitignore
   - ❌ License
7. Нажмите **"Create repository"**

## Шаг 2: Загрузка кода

### Способ 1: Через bat файлы (ПРОСТОЙ)

1. **Запустите `git_upload.bat`** (дважды кликните)
2. **Подождите** пока выполнится инициализация и коммит
3. **Скопируйте URL** вашего репозитория на GitHub
4. **Запустите `git_push.bat`**
5. **Вставьте URL** когда попросит
6. **Готово!** Код загружен

### Способ 2: Ручной (если bat файлы не работают)

Откройте командную строку в папке с ботом:

```cmd
# Инициализация git
git init

# Добавление всех файлов
git add .

# Создание коммита
git commit -m "Initial commit - EMDR Sales Bot"

# Подключение к GitHub (замените на ваш URL)
git remote add origin https://github.com/YOUR_USERNAME/emdr-sales-bot.git

# Отправка на GitHub
git push -u origin master
```

## Шаг 3: Проверка

1. Обновите страницу репозитория на GitHub
2. Вы должны увидеть все файлы бота
3. README.md должен отображаться автоматически

## Шаг 4: Развертывание на Railway

Теперь можно переходить к развертыванию:

1. Перейдите на [railway.app](https://railway.app)
2. **"New Project"** → **"Deploy from GitHub repo"**
3. Выберите ваш репозиторий `emdr-sales-bot`
4. В **"Variables"** добавьте:
   ```
   BOT_TOKEN = 8569735456:AAFY9EorGt55JK-loTzI-qT2OPCUhSaeQB8
   ADMIN_CHAT_ID = 119513044
   ```
5. Railway автоматически запустит бота!

## 🔧 Возможные проблемы

### "git is not recognized"
Установите Git: https://git-scm.com/downloads

### "Permission denied" при push
Используйте Personal Access Token вместо пароля:
1. На GitHub: Settings → Developer settings → Personal access tokens
2. Создайте токен с правами `repo`
3. Используйте токен вместо пароля

### "fatal: remote origin already exists"
```bash
git remote remove origin
git remote add origin YOUR_NEW_URL
```

## 📞 Нужна помощь?

Если что-то пошло не так, покажите ошибку - помогу исправить!
