#!/bin/bash
# Script per creare il file eseguibile con PyInstaller

echo "Installazione dipendenze..."
pip install pyinstaller openpyxl

echo "Creazione del file eseguibile..."
pyinstaller --onefile --windowed --name "Produzione Taralli" --icon=icon.ico main.py

echo "Fatto! Il file eseguibile si trova in: dist/Produzione Taralli.exe"
