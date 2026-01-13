#!/bin/bash
# ========================
# SCRIPT PRONTO PER GITHUB
# ========================
# Copia e incolla questi comandi nel terminale per pushare su GitHub

echo "========================================="
echo "  PRODUZIONE TARALLI - PUSH SU GITHUB"
echo "========================================="
echo ""
echo "Assicurati di avere:"
echo "1. Account GitHub creato"
echo "2. Repository vuoto creato su GitHub"
echo "3. Git installato"
echo ""
echo "Poi esegui i comandi sottostanti:"
echo ""
echo "========================================="
echo ""

# Comando 1: Entra nella cartella
echo "1. Entra nella cartella del progetto:"
echo "   cd /home/vlad/taralli"
echo ""

# Comando 2: Configura git
echo "2. Configura git (fare una volta sola):"
echo "   git config --global user.name \"Il Tuo Nome\""
echo "   git config --global user.email \"tua.email@azienda.it\""
echo ""

# Comando 3: Inizializza
echo "3. Inizializza il repository:"
echo "   git init"
echo ""

# Comando 4: Aggiungi file
echo "4. Aggiungi tutti i file:"
echo "   git add ."
echo ""

# Comando 5: Commit
echo "5. Crea il primo commit:"
echo "   git commit -m \"Initial commit: Produzione Taralli v1.0.0\""
echo ""

# Comando 6: Remote
echo "6. Aggiungi il repository remoto (SOSTITUISCI USERNAME):"
echo "   git remote add origin https://github.com/USERNAME/Produzione-Taralli.git"
echo ""

# Comando 7: Branch
echo "7. Imposta il branch principale:"
echo "   git branch -M main"
echo ""

# Comando 8: Push
echo "8. Effettua il push:"
echo "   git push -u origin main"
echo ""

echo "========================================="
echo "Verifica il risultato su:"
echo "https://github.com/USERNAME/Produzione-Taralli"
echo "========================================="
