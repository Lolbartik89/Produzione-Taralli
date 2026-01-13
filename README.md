# Produzione Taralli

Applicazione per la gestione della produzione di taralli con statistiche automatiche.

## Funzionalità

- ✅ Salva dati di produzione (gusto, impasti, pacci, grammatura)
- ✅ Normalizzazione automatica della resa a 400g
- ✅ Statistiche per giorno, settimana, mese e anno
- ✅ Modifica e eliminazione dei dati
- ✅ Backup automatici
- ✅ Export in Excel e CSV

## Installazione

### Opzione 1: Eseguibile (Windows)

1. Scarica il file `Produzione Taralli.exe`
2. Esegui il file
3. I dati verranno salvati automaticamente in: `C:\Users\[username]\Taralli_Produzione\`

### Opzione 2: Da sorgente (Python)

1. Assicurati di avere Python 3.7+ installato
2. Clona o scarica il progetto
3. Installa le dipendenze:
   ```bash
   pip install -r requirements.txt
   ```
4. Esegui l'applicazione:
   ```bash
   python main.py
   ```

## Utilizzo

### Salva Produzione
1. Seleziona il gusto dei taralli
2. Inserisci il numero di impasti
3. Seleziona la grammatura del pacco (300g, 350g, 400g, 500g)
4. Inserisci il numero di pacci prodotti
5. Clicca "Salva produzione"

**Nota**: La resa viene automaticamente normalizzata a 400g per permettere il confronto tra diverse grammature.

### Chiudi Giorno
- Crea un backup dei dati del giorno
- Aggiorna i totali del giorno e della settimana

### Chiudi Mese
- Aggiorna i totali di tutti i dati del mese

### Chiudi Anno
- Aggiorna i totali di tutti i dati dell'anno

## File di Dati

I dati vengono salvati automaticamente in:
- **Windows**: `C:\Users\[username]\Taralli_Produzione\`
- **Mac**: `/Users/[username]/Taralli_Produzione/`
- **Linux**: `/home/[username]/Taralli_Produzione/`

I file creati:
- `produzione_taralli.csv` - Dati in formato CSV
- `produzione_taralli.xlsx` - Dati in formato Excel
- `backup_taralli_[data].xlsx` - Backup giornalieri

## Creazione del file eseguibile

Se vuoi creare il tuo file exe:

1. Installa PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Esegui lo script di build:
   - Windows: `build.bat`
   - Linux/Mac: `bash build.sh`

3. Il file eseguibile sarà in: `dist/Produzione Taralli.exe`

## Supporto

Per problemi o suggerimenti, contatta lo sviluppatore.
