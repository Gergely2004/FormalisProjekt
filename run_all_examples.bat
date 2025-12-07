@echo off
REM Mindegyik példa futtatása

echo ========================================
echo Példa 1: Aritmetikai műveletek
echo ========================================
call .venv\Scripts\python.exe parser.py examples\example1.txt
echo.

echo ========================================
echo Példa 2: If-else vezérlés
echo ========================================
call .venv\Scripts\python.exe parser.py examples\example2.txt
echo.

echo ========================================
echo Példa 3: While ciklus (faktoriális)
echo ========================================
call .venv\Scripts\python.exe parser.py examples\example3.txt
echo.

echo ========================================
echo Példa 4: Függvények
echo ========================================
call .venv\Scripts\python.exe parser.py examples\example4.txt
echo.

echo ========================================
echo Példa 5: Komplex példa (Fibonacci)
echo ========================================
call .venv\Scripts\python.exe parser.py examples\example5.txt
echo.

echo Összes példa végrehajtva!
pause
