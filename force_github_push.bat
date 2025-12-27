@echo off
cd /d "C:\Users\МАМА\Desktop\FlexR\bot for"
echo.
echo === Force push на GitHub (если ничего не помогает) ===
echo.
echo ВНИМАНИЕ: Это перезапишет историю на GitHub!
echo Используйте только если уверены!
echo.

set /p CONFIRM="Вы уверены? (y/N): "
if /i not "%CONFIRM%"=="y" goto :exit

echo Шаг 1: Force push...
git push -u origin master --force
echo.

echo Готово! Код должен быть на GitHub.
echo.
:exit
pause
