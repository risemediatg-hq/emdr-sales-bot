@echo off
cd /d "C:\Users\МАМА\Desktop\FlexR\bot for"
echo.
echo === Полный сброс и перезагрузка на GitHub ===
echo.
echo ВНИМАНИЕ: Это удалит локальную историю git!
echo.

set /p CONFIRM="Продолжить? (y/N): "
if /i not "%CONFIRM%"=="y" goto :exit

echo Шаг 1: Удаление .git папки...
rd /s /q .git
echo.

echo Шаг 2: Инициализация нового git...
git init
echo.

echo Шаг 3: Добавление файлов...
git add .
echo.

echo Шаг 4: Создание коммита...
git commit -m "Fresh commit - EMDR Sales Bot"
echo.

echo Шаг 5: Подключение к GitHub...
git remote add origin https://github.com/risemediatg-hq/emdr-sales-bot.git
echo.

echo Шаг 6: Force push...
git push -u origin master --force
echo.

echo Готово! Код должен быть на GitHub.
echo Перейдите на https://github.com/risemediatg-hq/emdr-sales-bot
echo.
:exit
pause
