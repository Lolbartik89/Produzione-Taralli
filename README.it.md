# 🍪 Produzione Taralli - Sistema di Gestione

**Applicazione per la gestione completa della produzione di taralli**

Strumento software sviluppato per la gestione efficiente e professionale della produzione di taralli, con tracciamento completo dei dati, statistiche automatiche e gestione dei backup.

---

## 📋 Descrizione

Questa applicazione è stata sviluppata specificamente per l'azienda al fine di ottimizzare i processi di produzione e gestione dei dati relativi alla produzione di taralli.

Il sistema permette di:
- ✅ Registrare ogni lotto di produzione con dettagli completi
- ✅ Calcolare automaticamente la resa normalizzata a 400g
- ✅ Tracciare le statistiche per giorno, settimana, mese e anno
- ✅ Gestire diverse grammature di pacchi (300g, 350g, 400g, 500g)
- ✅ Mantenere backup automatici dei dati giornalieri
- ✅ Esportare i dati in Excel per analisi avanzate

---

## 🎯 Caratteristiche Principali

### 📊 Gestione Produzione
- Registrazione rapida di ogni lotto di produzione
- Inserimento gusto, numero impasti, grammatura pacco, quantità pacci
- **Normalizzazione automatica della resa** a 400g per confronti uniformi tra diverse grammature

### 📈 Statistiche e Analisi
- Totali giornalieri di produzione
- Statistiche settimanali
- Riepilogo mensile
- Analisi annuale completa

### 💾 Gestione Dati
- Salvataggio automatico in CSV e Excel
- Backup giornalieri quando si chiude il giorno
- Modifica e cancellazione dati
- Esportazione in Excel per analisi avanzate

### 🔄 Flusso di Lavoro
1. **Registra Produzione** - Inserisci i dati del lotto
2. **Chiudi Giorno** - Crea backup e calcola statistiche giornaliere
3. **Chiudi Mese** - Aggiorna totali mensili
4. **Chiudi Anno** - Aggiorna totali annuali

---

## 💻 Requisiti di Sistema

- **Python**: 3.7 o superiore
- **Sistemi Operativi**: Windows, macOS, Linux
- **Librerie**: openpyxl (scaricate automaticamente)

---

## 🚀 Installazione

### Opzione 1: Eseguibile Windows (Consigliato)

1. Scarica il file `Produzione-Taralli.exe`
2. Esegui il file
3. L'applicazione funzionerà immediatamente
4. I dati verranno salvati in: `C:\Users\[username]\Taralli_Produzione\`

### Opzione 2: Da Sorgente (Python)

1. Assicurati di avere Python 3.7+ installato
2. Clona il repository:
   ```bash
   git clone https://github.com/tuonome/Produzione-Taralli.git
   cd Produzione-Taralli
   ```

3. Installa le dipendenze:
   ```bash
   pip install -r requirements.txt
   ```

4. Avvia l'applicazione:
   ```bash
   python main.py
   ```

---

## 📖 Guida Utente

### Salvare una Produzione

1. Inserisci il **gusto** dei taralli (es. "Salato", "Pepe", "Formaggio")
2. Inserisci il **numero di impasti** prodotti
3. Seleziona la **grammatura** del pacco (300g, 350g, 400g, 500g)
4. Inserisci il **numero di pacci** prodotti
5. Clicca **"Salva produzione"**

La resa verrà calcolata automaticamente e normalizzata a 400g.

### Chiudere il Giorno

Clicca il bottone **"📌 Chiudi giorno"** per:
- Creare un backup dei dati del giorno
- Calcolare le statistiche giornaliere
- Aggiornare i totali della settimana

### Chiudere il Mese

Clicca il bottone **"📅 Chiudi mese"** per:
- Aggiornare i totali di tutti i dati del mese corrente

### Chiudere l'Anno

Clicca il bottone **"📆 Chiudi anno"** per:
- Aggiornare i totali di tutti i dati dell'anno corrente

### Modificare i Dati

1. Seleziona una riga nella tabella
2. Clicca **"✏️ Modifica riga"**
3. Modifica i dati nel modulo che appare
4. Clicca **"Salva modifiche"**

### Eliminare i Dati

1. Seleziona una riga nella tabella
2. Clicca **"🗑️ Elimina riga"**
3. Conferma l'eliminazione

---

## 📁 Struttura dei Dati

I dati vengono salvati automaticamente nella cartella:

**Windows**: `C:\Users\[username]\Taralli_Produzione\`
**macOS**: `/Users/[username]/Taralli_Produzione/`
**Linux**: `/home/[username]/Taralli_Produzione/`

### File Generati

- `produzione_taralli.csv` - Dati in formato CSV (compatibile con Excel)
- `produzione_taralli.xlsx` - Dati in formato Excel con statistiche
- `backup_taralli_[data].xlsx` - Backup automatici giornalieri

---

## 🔢 Formula di Calcolo della Resa

La resa viene normalizzata a 400g per permettere confronti uniformi tra diverse grammature:

```
Resa (400g) = (Pacci × Grammatura) / (Impasti × 400)
```

**Esempi:**
- **300g**: 100 pacci da 300g = (100 × 300) / (5 × 400) = 15 pacci equivalenti a 400g
- **400g**: 100 pacci da 400g = (100 × 400) / (5 × 400) = 20 pacci equivalenti a 400g
- **500g**: 100 pacci da 500g = (100 × 500) / (5 × 400) = 25 pacci equivalenti a 400g

---

## 🛠️ Sviluppo

### Compilare l'Eseguibile Windows

Se vuoi creare il tuo file eseguibile:

```bash
pip install pyinstaller
python build.bat
```

Il file eseguibile sarà disponibile in: `dist/Produzione Taralli.exe`

---

## 📊 Colonne Excel Disponibili

| Colonna | Descrizione |
|---------|-------------|
| Data | Data della produzione |
| Gusto | Tipo/gusto di tarallo |
| Impasti | Numero di impasti |
| Pacchi | Numero di pacchi prodotti |
| Resa | Resa normalizzata a 400g |
| Impasti Giorno | Totale impasti del giorno |
| Impasti Settimana | Totale impasti della settimana |
| Impasti Mese | Totale impasti del mese |
| Impasti Anno | Totale impasti dell'anno |
| Media Resa Giorno | Media resa giornaliera |
| Media Resa Settimana | Media resa settimanale |
| Media Resa Mese | Media resa mensile |
| Media Resa Anno | Media resa annuale |

---

## ❓ Domande Frequenti

**D: Dove vengono salvati i miei dati?**
R: I dati vengono salvati automaticamente in una cartella "Taralli_Produzione" nella tua directory home. Puoi accedervi da File Explorer o Finder.

**D: Posso modificare i dati dopo averli salvati?**
R: Sì! Clicca su una riga nella tabella e usa il bottone "Modifica riga".

**D: Cosa succede se ho chiuso il giorno per sbaglio?**
R: Nessun problema! I dati rimangono salvati. Puoi aprire il backup dal file backup_taralli_[data].xlsx.

**D: Posso esportare i dati per analisi esterne?**
R: Sì! Tutti i dati sono disponibili nel file produzione_taralli.xlsx che puoi aprire con Excel o qualsiasi programma di spreadsheet.

**D: Qual è la differenza tra le varie grammature?**
R: L'applicazione normalizza automaticamente la resa a 400g, quindi puoi confrontare direttamente i dati indipendentemente dalla grammatura utilizzata.

---

## 📞 Supporto

Per supporto tecnico o segnalazione di bug, contatta lo sviluppatore.

---

## 📄 Licenza

Proprietario - Uso Esclusivo Aziendale

---

**Versione**: 1.0.0  
**Ultimo Aggiornamento**: Gennaio 2026  
**Sviluppato per**: Azienda di Produzione Taralli
