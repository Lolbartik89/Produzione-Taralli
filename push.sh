#!/bin/bash
# Script automatico per pushare su GitHub

echo "==================================="
echo "Push Automatico su GitHub"
echo "==================================="
echo ""

# Controlla se git è installato
if ! command -v git &> /dev/null; then
    echo "❌ Git non è installato. Scaricalo da https://git-scm.com/"
    exit 1
fi

# Controlla se il repository remoto è configurato
if ! git remote get-url origin &> /dev/null; then
    echo "❌ Repository remoto non configurato"
    echo ""
    echo "Esegui questi comandi prima:"
    echo "git remote add origin https://github.com/USERNAME/Produzione-Taralli.git"
    exit 1
fi

# Configura git user (facoltativo, salta se già configurato)
echo "Configurazione Git (facoltativo):"
read -p "Inserisci il tuo nome (lascia vuoto per saltare): " gitname
read -p "Inserisci la tua email (lascia vuoto per saltare): " gitemail

if [ ! -z "$gitname" ]; then
    git config user.name "$gitname"
fi

if [ ! -z "$gitemail" ]; then
    git config user.email "$gitemail"
fi

echo ""
echo "Aggiunta file al staging..."
git add .

echo "Commit dei file..."
read -p "Inserisci il messaggio del commit (di default: 'Update'): " commitmsg
commitmsg=${commitmsg:-Update}

git commit -m "$commitmsg"

echo ""
echo "Push al repository remoto..."
git push -u origin main

echo ""
echo "✅ Push completato!"
echo ""
echo "Visualizza il tuo repository su:"
echo "$(git remote get-url origin)"
