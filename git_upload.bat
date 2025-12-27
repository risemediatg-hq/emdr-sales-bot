@echo off
cd /d "C:\Users\МАМА\Desktop\FlexR\bot for"
echo.
echo === Git Upload Script for EMDR Bot ===
echo.
echo Шаг 1: Инициализация git...
git init

echo.
echo Шаг 2: Добавление файлов...
git add .

echo.
echo Шаг 3: Создание коммита...
git commit -m "Initial commit - EMDR Sales Bot"

echo.
echo Готово! Теперь нужно подключить к GitHub.
echo.
echo Откройте ваш репозиторий на GitHub и скопируйте URL.
echo Затем выполните команду:
echo git remote add origin YOUR_GITHUB_URL
echo git push -u origin master
echo.
pause
