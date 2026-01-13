@echo off
REM Script automatico per pushare su GitHub su Windows

echo ===================================
echo Push Automatico su GitHub
echo ===================================
echo.

REM Controlla se git è installato
git --version >nul 2>&1
if errorlevel 1 (
    echo Error: Git non è installato. Scaricalo da https://git-scm.com/
    pause
    exit /b 1
)

REM Controlla se il repository remoto è configurato
git remote get-url origin >nul 2>&1
if errorlevel 1 (
    echo Error: Repository remoto non configurato
    echo.
    echo Esegui questi comandi prima:
    echo git remote add origin https://github.com/USERNAME/Produzione-Taralli.git
    pause
    exit /b 1
)

echo Configurazione Git
set /p gitname="Inserisci il tuo nome (lascia vuoto per saltare): "
set /p gitemail="Inserisci la tua email (lascia vuoto per saltare): "

if not "%gitname%"=="" (
    git config user.name "%gitname%"
)

if not "%gitemail%"=="" (
    git config user.email "%gitemail%"
)

echo.
echo Aggiunta file al staging...
git add .

echo Commit dei file...
set /p commitmsg="Inserisci il messaggio del commit (di default: 'Update'): "
if "%commitmsg%"=="" (
    set commitmsg=Update
)

git commit -m "%commitmsg%"

echo.
echo Push al repository remoto...
git push -u origin main

echo.
echo Success! Push completato!
echo.
echo Visualizza il tuo repository su GitHub
pause
