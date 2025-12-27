@echo off
cd /d "C:\Users\МАМА\Desktop\FlexR\bot for"
echo.
echo === Диагностика GitHub проблемы ===
echo.

echo Текущая директория: %CD%
echo.

echo 1. Статус git:
git status
echo.

echo 2. Remote репозитории:
git remote -v
echo.

echo 3. Лог коммитов:
git log --oneline -5
echo.

echo 4. Проверка соединения с GitHub:
git ls-remote origin
echo.

echo 5. Текущая ветка:
git branch -a
echo.

echo === КОНЕЦ ДИАГНОСТИКИ ===
echo.
echo Покажите этот вывод для диагностики проблемы!
echo.
pause
