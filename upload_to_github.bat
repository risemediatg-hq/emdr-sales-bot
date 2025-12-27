@echo off
cd /d "C:\Users\МАМА\Desktop\FlexR\bot for"
echo.
echo === ПРОСТАЯ ЗАГРУЗКА НА GITHUB ===
echo.
echo Этот скрипт загрузит все файлы на GitHub
echo.

set /p CONFIRM="Продолжить? (y/N): "
if /i not "%CONFIRM%"=="y" goto :exit

echo.
echo Шаг 1: Очистка старого git (если есть)...
if exist .git rd /s /q .git

echo.
echo Шаг 2: Инициализация git...
git init

echo.
echo Шаг 3: Добавление файлов...
git add .

echo.
echo Шаг 4: Создание коммита...
git commit -m "Upload EMDR Sales Bot files"

echo.
echo Шаг 5: Подключение к GitHub...
git remote add origin https://github.com/risemediatg-hq/emdr-sales-bot.git

echo.
echo Шаг 6: Загрузка на GitHub...
git push -u origin master --force

echo.
echo ✅ ГОТОВО! Проверьте: https://github.com/risemediatg-hq/emdr-sales-bot
echo.
echo Следующий шаг: Развертывание на Railway
echo.
:exit
pause
