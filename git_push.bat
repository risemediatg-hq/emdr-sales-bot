@echo off
cd /d "C:\Users\МАМА\Desktop\FlexR\bot for"
echo.
echo === Подключение к GitHub ===
echo.
echo Вставьте URL вашего GitHub репозитория:
set /p GITHUB_URL="GitHub URL: "

echo.
echo Подключаю к GitHub...
git remote add origin %GITHUB_URL%

echo.
echo Отправляю код на GitHub...
git push -u origin master

echo.
echo Готово! Проверьте ваш репозиторий на GitHub.
echo.
pause
