@echo off
cd /d "C:\Users\МАМА\Desktop\FlexR\bot for"
echo.
echo === Диагностика и исправление GitHub push ===
echo.

echo Шаг 1: Проверка статуса...
git status
echo.

echo Шаг 2: Проверка remote origin...
git remote -v
echo.

echo Шаг 3: Синхронизация с GitHub (pull --allow-unrelated-histories)...
git pull origin master --allow-unrelated-histories
echo.

echo Шаг 4: Повторный push...
git push -u origin master
echo.

echo Готово! Если все прошло успешно - код на GitHub.
echo Если ошибка - покажите что написано.
echo.
pause
