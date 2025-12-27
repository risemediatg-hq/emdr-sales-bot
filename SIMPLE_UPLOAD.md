# 📤 ПРОСТАЯ ЗАГРУЗКА НА GITHUB

## ВАРИАНТ 1: Через сайт GitHub (Самый простой!)

1. **Откройте репозиторий** на GitHub: https://github.com/risemediatg-hq/emdr-sales-bot

2. **Нажмите "Add file"** → **"Upload files"**

3. **Перетащите файлы** из папки `C:\Users\МАМА\Desktop\FlexR\bot for`:
   - main.py
   - handlers.py
   - config.py
   - requirements.txt
   - railway.json
   - README.md
   - DEPLOYMENT_GUIDE.md

4. **Внизу страницы** напишите:
   - **Commit message:** `Upload bot files`
   - Нажмите **"Commit changes"**

5. **Готово!** Все файлы на GitHub

---

## ВАРИАНТ 2: Через командную строку (Если Git установлен)

### Шаг 1: Откройте командную строку
Нажмите Win + R, введите `cmd`, нажмите Enter

### Шаг 2: Перейдите в папку с ботом
```
cd "C:\Users\МАМА\Desktop\FlexR\bot for"
```

### Шаг 3: Настройте Git
```
git init
git add .
git commit -m "Upload bot files"
```

### Шаг 4: Подключите к GitHub
```
git remote add origin https://github.com/risemediatg-hq/emdr-sales-bot.git
git push -u origin master --force
```

### Шаг 5: Готово!

---

## ВАРИАНТ 3: Скачать как ZIP и загрузить

1. **Создайте ZIP** из папки `bot for`
2. **Разархивируйте** на компьютере в новую папку
3. **Загрузите файлы** через сайт GitHub (Вариант 1)

---

## 🔍 ПРОВЕРКА

После загрузки:
- Откройте репозиторий на GitHub
- Должны быть видны все файлы
- README.md должен отображаться

## 🚀 СЛЕДУЮЩИЙ ШАГ: Railway

После загрузки на GitHub:
1. Перейдите на https://railway.app
2. "New Project" → "Deploy from GitHub repo"
3. Выберите `emdr-sales-bot`
4. В Variables добавьте:
   - BOT_TOKEN = 8569735456:AAFY9EorGt55JK-loTzI-qT2OPCUhSaeQB8
   - ADMIN_CHAT_ID = 119513044

**ГОТОВО! Бот будет работать 24/7** 🎉
