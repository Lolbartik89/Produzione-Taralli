# Istruzioni per il Push su GitHub

## Passo 1: Crea un nuovo repository su GitHub

1. Vai su https://github.com/new
2. Inserisci il nome: **Produzione-Taralli**
3. Descrizione: *Applicazione per la gestione della produzione di taralli*
4. Seleziona **Private** (privato) se è solo per la tua azienda
5. Clicca **Create repository**

## Passo 2: Configura Git in locale

Apri il terminale nella cartella del progetto e esegui questi comandi:

```bash
# Inizializza il repository git (se non già fatto)
git init

# Aggiungi il tuo nome e email
git config user.name "Il tuo nome"
git config user.email "tua.email@azienda.it"

# Aggiungi tutti i file al staging
git add .

# Crea il primo commit
git commit -m "Initial commit: Produzione Taralli v1.0.0"

# Aggiungi il repository remoto (sostituisci USERNAME)
git remote add origin https://github.com/USERNAME/Produzione-Taralli.git

# Effettua il push al branch main
git branch -M main
git push -u origin main
```

## Passo 3: Verifica il push

1. Vai su https://github.com/USERNAME/Produzione-Taralli
2. Verifica che tutti i file siano visibili
3. Controlla che il README.it.md sia visualizzato correttamente

## Aggiornamenti Futuri

Per aggiornamenti successivi:

```bash
# Aggiungi i file modificati
git add .

# Crea un commit con un messaggio descrittivo
git commit -m "Fix: descrizione della modifica"

# Effettua il push
git push
```

## Comandi Utili

```bash
# Vedere lo stato attuale
git status

# Vedere la cronologia dei commit
git log

# Annullare l'ultimo commit (non pushato)
git reset HEAD~1

# Clonare il repository in un altro computer
git clone https://github.com/USERNAME/Produzione-Taralli.git
```

---

**Nota**: Quando esegui `git push` la prima volta, potrebbe chiederti di autenticarti. Usa il tuo token GitHub (non la password).

Per generare un token:
1. Vai su https://github.com/settings/tokens
2. Clicca "Generate new token"
3. Seleziona "repo" come scope
4. Copia il token e usalo come password quando git lo richiede
