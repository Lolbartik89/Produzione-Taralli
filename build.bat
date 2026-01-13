@echo off
REM Script per creare il file eseguibile con PyInstaller su Windows

echo Installazione dipendenze...
pip install pyinstaller openpyxl

echo Creazione del file eseguibile...
pyinstaller --onefile --windowed --name "Produzione Taralli" main.py

echo Fatto! Il file eseguibile si trova in: dist\Produzione Taralli.exe
pause
