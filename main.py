import tkinter as tk
from tkinter import messagebox, ttk
import csv
from datetime import date, datetime, timedelta
import os
from openpyxl import Workbook, load_workbook
from pathlib import Path

# Crea la cartella per i dati se non esiste
DATA_FOLDER = os.path.join(str(Path.home()), "Taralli_Produzione")
if not os.path.exists(DATA_FOLDER):
    os.makedirs(DATA_FOLDER)

FILE_NAME = os.path.join(DATA_FOLDER, "produzione_taralli.csv")
EXCEL_FILE = os.path.join(DATA_FOLDER, "produzione_taralli.xlsx")

# INTERFACCIA
root = tk.Tk()
root.title("Produzione Taralli")

# Frame per l'input
input_frame = tk.Frame(root)
input_frame.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

tk.Label(input_frame, text="Gusto taralli").grid(row=0, column=0)
entry_gusto = tk.Entry(input_frame)
entry_gusto.grid(row=0, column=1)

tk.Label(input_frame, text="Numero impasti").grid(row=1, column=0)
entry_impasti = tk.Entry(input_frame)
entry_impasti.grid(row=1, column=1)

tk.Label(input_frame, text="Grammatura pacco").grid(row=2, column=0)
gramatura_var = tk.StringVar(value="400")
gramatura_menu = ttk.Combobox(input_frame, textvariable=gramatura_var, values=["300", "350", "400", "500"], state="readonly", width=10)
gramatura_menu.grid(row=2, column=1)

tk.Label(input_frame, text="Pacchi").grid(row=3, column=0)
entry_pacchi = tk.Entry(input_frame)
entry_pacchi.grid(row=3, column=1)

btn = tk.Button(input_frame, text="Salva produzione")
btn.grid(row=4, column=0, columnspan=2, pady=10)

# Frame для i pulsanti di controllo
control_frame = tk.Frame(root)
control_frame.grid(row=2, column=0, columnspan=3, padx=10, pady=10)

btn_delete = tk.Button(control_frame, text="🗑️ Elimina riga", fg="red")
btn_delete.pack(side=tk.LEFT, padx=5)

btn_edit = tk.Button(control_frame, text="✏️ Modifica riga")
btn_edit.pack(side=tk.LEFT, padx=5)

btn_close_day = tk.Button(control_frame, text="📌 Chiudi giorno", fg="green")
btn_close_day.pack(side=tk.LEFT, padx=5)

btn_close_month = tk.Button(control_frame, text="📅 Chiudi mese", fg="blue")
btn_close_month.pack(side=tk.LEFT, padx=5)

btn_close_year = tk.Button(control_frame, text="📆 Chiudi anno", fg="purple")
btn_close_year.pack(side=tk.LEFT, padx=5)

# Frame per la statistica del giorno
stats_frame = tk.Frame(root, relief=tk.SUNKEN, borderwidth=2)
stats_frame.grid(row=0, column=2, padx=10, pady=10, sticky="nsew")

tk.Label(stats_frame, text="Statistica Giorno", font=("Arial", 10, "bold")).pack(pady=5)
label_impasti = tk.Label(stats_frame, text="Impasti oggi: 0", font=("Arial", 9))
label_impasti.pack(pady=5)
label_resa = tk.Label(stats_frame, text="Media resa: 0", font=("Arial", 9))
label_resa.pack(pady=5)

# Frame per la tabella
table_frame = tk.Frame(root)
table_frame.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky="nsew")

tk.Label(table_frame, text="Storico produzioni", font=("Arial", 10, "bold")).pack()

# Tabella con scrollbar
columns = ("Data", "Gusto", "Impasti", "Pacchi 400g", "Resa")
tree = ttk.Treeview(table_frame, columns=columns, height=10, show='headings')

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)

scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscroll=scrollbar.set)

tree.pack(side=tk.LEFT)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# FUNZIONI (definite dopo i widget)
def inizializza_excel():
    """Inizializza il file Excel con la struttura completa"""
    if os.path.exists(EXCEL_FILE):
        return  # File già esiste
    
    wb = Workbook()
    ws = wb.active
    ws.title = "Produzioni"
    
    # Header principale
    headers = ["Data", "Gusto", "Impasti", "Pacchi 400g", "Resa",
               "Impasti Giorno", "Impasti Settimana", "Impasti Mese", "Impasti Anno",
               "Media Resa Giorno", "Media Resa Settimana", "Media Resa Mese", "Media Resa Anno"]
    
    ws.append(headers)
    
    # Imposta larghezza colonne
    widths = [12, 15, 12, 15, 12, 15, 16, 15, 15, 17, 19, 16, 16]
    for idx, width in enumerate(widths, 1):
        ws.column_dimensions[chr(64 + idx)].width = width
    
    wb.save(EXCEL_FILE)

def carica_dati_tabella():
    """Carica i dati dal CSV nella tabella"""
    # Pulisci la tabella
    for item in tree.get_children():
        tree.delete(item)
    
    # Carica i dati se il file esiste
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r', encoding='utf-8') as f:
            reader = csv.reader(f, delimiter=';')
            next(reader)  # Salta l'intestazione
            for row in reader:
                if row:  # Se la riga non è vuota
                    tree.insert('', tk.END, values=row)
    
    # Aggiorna la statistica per oggi
    aggiorna_statistica()

def aggiorna_statistica():
    """Aggiorna la statistica del giorno selezionato"""
    data_selezionata = date.today().isoformat()
    
    total_impasti = 0
    total_resa = 0
    count = 0
    
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r', encoding='utf-8') as f:
            reader = csv.reader(f, delimiter=';')
            next(reader)  # Salta l'intestazione
            for row in reader:
                if row and row[0] == data_selezionata:
                    try:
                        total_impasti += int(row[2])  # Impasti
                        total_resa += float(row[4])   # Resa
                        count += 1
                    except:
                        pass
    
    # Aggiorna i label
    if count > 0:
        media_resa = round(total_resa / count, 2)
        label_impasti.config(text=f"Impasti oggi: {total_impasti}")
        label_resa.config(text=f"Media resa: {media_resa}")
    else:
        label_impasti.config(text="Impasti oggi: 0")
        label_resa.config(text="Media resa: 0")

def calcola_totali():
    """Calcola i totali per giorno, settimana, mese e anno"""
    oggi = date.today().isoformat()
    data_oggi = date.today()
    
    # Calcola le date limite
    inizio_settimana = data_oggi - timedelta(days=data_oggi.weekday())
    fine_settimana = inizio_settimana + timedelta(days=6)
    
    inizio_mese = data_oggi.replace(day=1)
    if data_oggi.month == 12:
        fine_mese = data_oggi.replace(year=data_oggi.year + 1, month=1, day=1) - timedelta(days=1)
    else:
        fine_mese = data_oggi.replace(month=data_oggi.month + 1, day=1) - timedelta(days=1)
    
    inizio_anno = data_oggi.replace(month=1, day=1)
    fine_anno = data_oggi.replace(month=12, day=31)
    
    totali = {
        'giorno': {'impasti': 0, 'resa': 0, 'count': 0},
        'settimana': {'impasti': 0, 'resa': 0, 'count': 0},
        'mese': {'impasti': 0, 'resa': 0, 'count': 0},
        'anno': {'impasti': 0, 'resa': 0, 'count': 0}
    }
    
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r', encoding='utf-8') as f:
            reader = csv.reader(f, delimiter=';')
            next(reader)  # Salta intestazione
            for row in reader:
                if row:
                    try:
                        data_row_str = row[0]
                        data_row = datetime.fromisoformat(data_row_str).date()
                        impasti = int(row[2])
                        resa = float(row[4])
                        
                        # Giorno
                        if data_row == data_oggi:
                            totali['giorno']['impasti'] += impasti
                            totali['giorno']['resa'] += resa
                            totali['giorno']['count'] += 1
                        
                        # Settimana
                        if inizio_settimana <= data_row <= fine_settimana:
                            totali['settimana']['impasti'] += impasti
                            totali['settimana']['resa'] += resa
                            totali['settimana']['count'] += 1
                        
                        # Mese
                        if inizio_mese <= data_row <= fine_mese:
                            totali['mese']['impasti'] += impasti
                            totali['mese']['resa'] += resa
                            totali['mese']['count'] += 1
                        
                        # Anno
                        if inizio_anno <= data_row <= fine_anno:
                            totali['anno']['impasti'] += impasti
                            totali['anno']['resa'] += resa
                            totali['anno']['count'] += 1
                    except:
                        pass
    
    return totali

def elimina_riga():
    """Elimina la riga selezionata dalla tabella"""
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Attenzione", "Seleziona una riga da eliminare")
        return
    
    if not messagebox.askyesno("Conferma", "Sei sicuro di voler eliminare questa riga?"):
        return
    
    # Leggi i dati dalla riga selezionata
    item = selected[0]
    row_data = tree.item(item)['values']
    row_data_str = [str(x) for x in row_data]  # Converti in stringhe
    
    # Leggi tutti i dati e riscrivi il file CSV senza la riga selezionata
    rows = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r', encoding='utf-8') as f:
            reader = csv.reader(f, delimiter=';')
            header = next(reader)
            rows.append(header)
            for row in reader:
                if row != row_data_str:
                    rows.append(row)
    
    # Riscrivi il CSV
    with open(FILE_NAME, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=';')
        writer.writerows(rows)
    
    # Aggiorna Excel
    if os.path.exists(EXCEL_FILE):
        wb = load_workbook(EXCEL_FILE)
        ws = wb.active
        # Trova e elimina la riga
        for row_idx, row in enumerate(ws.iter_rows(min_row=2, max_col=5), start=2):
            cell_values = [str(cell.value) if cell.value is not None else '' for cell in row]
            if cell_values == row_data_str:
                ws.delete_rows(row_idx, 1)
                break
        wb.save(EXCEL_FILE)
    
    messagebox.showinfo("OK", "Riga eliminata correttamente ✅")
    carica_dati_tabella()

def modifica_riga():
    """Modifica la riga selezionata"""
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Attenzione", "Seleziona una riga da modificare")
        return
    
    item = selected[0]
    row_data = tree.item(item)['values']
    
    # Crea finestra di modifica
    edit_window = tk.Toplevel(root)
    edit_window.title("Modifica riga")
    edit_window.geometry("300x250")
    
    tk.Label(edit_window, text="Data").grid(row=0, column=0, sticky="w", padx=10, pady=5)
    entry_data = tk.Entry(edit_window)
    entry_data.insert(0, row_data[0])
    entry_data.grid(row=0, column=1, padx=10, pady=5)
    entry_data.config(state='readonly')  # Data non modificabile
    
    tk.Label(edit_window, text="Gusto").grid(row=1, column=0, sticky="w", padx=10, pady=5)
    entry_gusto_edit = tk.Entry(edit_window)
    entry_gusto_edit.insert(0, row_data[1])
    entry_gusto_edit.grid(row=1, column=1, padx=10, pady=5)
    
    tk.Label(edit_window, text="Impasti").grid(row=2, column=0, sticky="w", padx=10, pady=5)
    entry_impasti_edit = tk.Entry(edit_window)
    entry_impasti_edit.insert(0, row_data[2])
    entry_impasti_edit.grid(row=2, column=1, padx=10, pady=5)
    
    tk.Label(edit_window, text="Pacchi 400g").grid(row=3, column=0, sticky="w", padx=10, pady=5)
    entry_pacchi_edit = tk.Entry(edit_window)
    entry_pacchi_edit.insert(0, row_data[3])
    entry_pacchi_edit.grid(row=3, column=1, padx=10, pady=5)
    
    def salva_modifica():
        try:
            impasti = int(entry_impasti_edit.get())
            pacchi = int(entry_pacchi_edit.get())
            resa = round(pacchi / impasti, 2)
        except:
            messagebox.showerror("Errore", "Inserisci numeri validi")
            return
        
        new_row = [row_data[0], entry_gusto_edit.get(), str(impasti), str(pacchi), str(resa)]
        old_row_data = [str(x) for x in row_data]
        
        # Aggiorna CSV
        rows = []
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, 'r', encoding='utf-8') as f:
                reader = csv.reader(f, delimiter=';')
                header = next(reader)
                rows.append(header)
                for row in reader:
                    if row == old_row_data:
                        rows.append(new_row)
                    else:
                        rows.append(row)
        
        with open(FILE_NAME, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f, delimiter=';')
            writer.writerows(rows)
        
        # Aggiorna Excel
        if os.path.exists(EXCEL_FILE):
            wb = load_workbook(EXCEL_FILE)
            ws = wb.active
            for row_idx, row in enumerate(ws.iter_rows(min_row=2, max_col=5), start=2):
                cell_values = [cell.value for cell in row]
                if cell_values == old_row_data:
                    ws.cell(row=row_idx, column=1, value=new_row[0])
                    ws.cell(row=row_idx, column=2, value=new_row[1])
                    ws.cell(row=row_idx, column=3, value=impasti)
                    ws.cell(row=row_idx, column=4, value=pacchi)
                    ws.cell(row=row_idx, column=5, value=resa)
                    break
            wb.save(EXCEL_FILE)
        
        messagebox.showinfo("OK", "Riga modificata correttamente ✅")
        edit_window.destroy()
        carica_dati_tabella()
    
    btn_salva = tk.Button(edit_window, text="Salva modifiche", command=salva_modifica)
    btn_salva.grid(row=4, column=0, columnspan=2, pady=10)

def chiudi_giorno():
    """Chiude il giorno: archivia i dati e aggiorna i totali"""
    data_oggi = date.today().isoformat()
    
    # Crea un file di backup per il giorno
    backup_file = f"backup_taralli_{data_oggi}.xlsx"
    
    # Calcola i totali per il giorno e la settimana
    totali = calcola_totali()
    
    # Copia i dati di oggi in un backup
    if os.path.exists(EXCEL_FILE):
        wb = load_workbook(EXCEL_FILE)
        ws = wb.active
        
        # Filtra solo i dati di oggi
        backup_wb = Workbook()
        backup_ws = backup_wb.active
        backup_ws.append(["Data", "Gusto", "Impasti", "Pacchi 400g", "Resa"])
        
        has_today_data = False
        total_impasti = 0
        total_resa = 0
        count = 0
        
        for row in ws.iter_rows(min_row=2, values_only=True):
            if row[0] == data_oggi:
                backup_ws.append(row)
                has_today_data = True
                total_impasti += int(row[2])  # Somma impasti
                total_resa += float(row[4])   # Somma resa
                count += 1
        
        if not has_today_data:
            messagebox.showwarning("Attenzione", "Non ci sono dati per oggi da archiviare")
            return
        
        # Aggiungi riga di riepilogo nel backup
        media_resa = round(total_resa / count, 2) if count > 0 else 0
        backup_ws.append(["", "TOTALE", total_impasti, "", media_resa])
        
        backup_wb.save(backup_file)
        messagebox.showinfo("✅ Backup creato", f"Dati archiviati in:\n{backup_file}\n\nTotale impasti: {total_impasti}\nMedia resa: {media_resa}")
        
        # Aggiorna le colonne di totali nel file principale
        wb = load_workbook(EXCEL_FILE)
        ws = wb.active
        
        # Prepara i valori per le nuove colonne
        impasti_giorno = totali['giorno']['impasti']
        impasti_settimana = totali['settimana']['impasti']
        
        media_resa_giorno = round(totali['giorno']['resa'] / totali['giorno']['count'], 2) if totali['giorno']['count'] > 0 else 0
        media_resa_settimana = round(totali['settimana']['resa'] / totali['settimana']['count'], 2) if totali['settimana']['count'] > 0 else 0
        
        # Aggiorna tutte le righe di oggi con i totali della giornata e della settimana
        for row_idx, row in enumerate(ws.iter_rows(min_row=2), start=2):
            if row[0].value == data_oggi:
                ws.cell(row=row_idx, column=6, value=impasti_giorno)      # Impasti Giorno (colonna F)
                ws.cell(row=row_idx, column=7, value=impasti_settimana)   # Impasti Settimana (colonna G)
                ws.cell(row=row_idx, column=10, value=media_resa_giorno)  # Media Resa Giorno (colonna J)
                ws.cell(row=row_idx, column=11, value=media_resa_settimana) # Media Resa Settimana (colonna K)
        
        wb.save(EXCEL_FILE)
        messagebox.showinfo("✅ Giorno chiuso", "I totali del giorno sono stati aggiornati")
        carica_dati_tabella()

def chiudi_mese():
    """Chiude il mese: aggiorna i totali del mese per tutti i dati del mese"""
    data_oggi = date.today()
    
    # Calcola i totali per il mese
    totali = calcola_totali()
    
    if totali['mese']['count'] == 0:
        messagebox.showwarning("Attenzione", "Non ci sono dati per questo mese da archiviare")
        return
    
    impasti_mese = totali['mese']['impasti']
    media_resa_mese = round(totali['mese']['resa'] / totali['mese']['count'], 2) if totali['mese']['count'] > 0 else 0
    
    # Aggiorna tutte le righe del mese corrente con i totali del mese
    if os.path.exists(EXCEL_FILE):
        wb = load_workbook(EXCEL_FILE)
        ws = wb.active
        
        inizio_mese = data_oggi.replace(day=1)
        # Calcola l'ultimo giorno del mese
        if data_oggi.month == 12:
            fine_mese = data_oggi.replace(year=data_oggi.year + 1, month=1, day=1) - timedelta(days=1)
        else:
            fine_mese = data_oggi.replace(month=data_oggi.month + 1, day=1) - timedelta(days=1)
        
        for row_idx, row in enumerate(ws.iter_rows(min_row=2), start=2):
            if row[0].value:
                try:
                    data_row = datetime.fromisoformat(row[0].value).date()
                    if inizio_mese <= data_row <= fine_mese:
                        ws.cell(row=row_idx, column=8, value=impasti_mese)        # Impasti Mese (colonna H)
                        ws.cell(row=row_idx, column=12, value=media_resa_mese)    # Media Resa Mese (colonna L)
                except:
                    pass
        
        wb.save(EXCEL_FILE)
    
    messagebox.showinfo("✅ Mese chiuso", f"Totali del mese aggiornati\nImpasti: {impasti_mese}\nMedia resa: {media_resa_mese}")
    carica_dati_tabella()

def chiudi_anno():
    """Chiude l'anno: aggiorna i totali dell'anno per tutti i dati dell'anno"""
    data_oggi = date.today()
    
    # Calcola i totali per l'anno
    totali = calcola_totali()
    
    if totali['anno']['count'] == 0:
        messagebox.showwarning("Attenzione", "Non ci sono dati per questo anno da archiviare")
        return
    
    impasti_anno = totali['anno']['impasti']
    media_resa_anno = round(totali['anno']['resa'] / totali['anno']['count'], 2) if totali['anno']['count'] > 0 else 0
    
    # Aggiorna tutte le righe dell'anno corrente con i totali dell'anno
    if os.path.exists(EXCEL_FILE):
        wb = load_workbook(EXCEL_FILE)
        ws = wb.active
        
        inizio_anno = data_oggi.replace(month=1, day=1)
        fine_anno = data_oggi.replace(month=12, day=31)
        
        for row_idx, row in enumerate(ws.iter_rows(min_row=2), start=2):
            if row[0].value:
                try:
                    data_row = datetime.fromisoformat(row[0].value).date()
                    if inizio_anno <= data_row <= fine_anno:
                        ws.cell(row=row_idx, column=9, value=impasti_anno)       # Impasti Anno (colonna I)
                        ws.cell(row=row_idx, column=13, value=media_resa_anno)   # Media Resa Anno (colonna M)
                except:
                    pass
        
        wb.save(EXCEL_FILE)
    
    messagebox.showinfo("✅ Anno chiuso", f"Totali dell'anno aggiornati\nImpasti: {impasti_anno}\nMedia resa: {media_resa_anno}")
    carica_dati_tabella()

def salva_dati():
    gusto = entry_gusto.get()
    impasti = entry_impasti.get()
    pacchi = entry_pacchi.get()
    gramatura = gramatura_var.get()

    if not gusto or not impasti or not pacchi:
        messagebox.showerror("Errore", "Compila tutti i campi")
        return

    try:
        impasti = int(impasti)
        pacchi = int(pacchi)
        gramatura_int = int(gramatura)
        
        # Calcola la resa normalizzata a 400g
        # Formula: resa_400g = (pacchi * gramatura) / (impasti * 400)
        resa = round((pacchi * gramatura_int) / (impasti * 400), 2)
    except:
        messagebox.showerror("Errore", "Inserisci numeri validi")
        return

    oggi = date.today().isoformat()

    # Controlla se il file CSV esiste
    file_exists = os.path.exists(FILE_NAME)

    # Scrivi nel file CSV
    with open(FILE_NAME, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=';')
        
        # Se il file non esiste, scrivi l'intestazione
        if not file_exists:
            writer.writerow(["Data", "Gusto", "Impasti", f"Pacchi {gramatura}g", "Resa"])
        
        # Scrivi i dati
        writer.writerow([oggi, gusto, impasti, pacchi, resa])

    # Scrivi nel file Excel
    if not os.path.exists(EXCEL_FILE):
        inizializza_excel()
    
    wb = load_workbook(EXCEL_FILE)
    ws = wb.active
    
    # Aggiungi la riga con solo i dati principali (senza i totali per periodi)
    ws.append([oggi, gusto, impasti, pacchi, resa, "", "", "", "", "", "", "", ""])
    
    wb.save(EXCEL_FILE)

    messagebox.showinfo("OK", "Dati salvati correttamente ✅\nCSV e Excel aggiornati")

    # Aggiorna la tabella
    carica_dati_tabella()

    entry_gusto.delete(0, tk.END)
    entry_impasti.delete(0, tk.END)
    entry_pacchi.delete(0, tk.END)
    gramatura_var.set("400")

# Assegna i comandi ai pulsanti
btn.config(command=salva_dati)
btn_delete.config(command=elimina_riga)
btn_edit.config(command=modifica_riga)
btn_close_day.config(command=chiudi_giorno)
btn_close_month.config(command=chiudi_mese)
btn_close_year.config(command=chiudi_anno)

# Carica i dati all'avvio
inizializza_excel()
carica_dati_tabella()

root.mainloop()
