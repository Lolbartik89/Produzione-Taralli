#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script di test per l'applicazione Taralli
"""

import tkinter as tk
from tkinter import messagebox
from openpyxl import Workbook, load_workbook
from datetime import date
import os

FILE_NAME = "produzione_taralli.xlsx"

def salva_dati(gusto, impasti, pacchi):
    """Funzione di salvataggio dati"""
    
    if not gusto or not impasti or not pacchi:
        return False, "Compila tutti i campi"

    try:
        impasti = int(impasti)
        pacchi = int(pacchi)
        resa = round(pacchi / impasti, 2)
    except:
        return False, "Inserisci numeri validi"

    oggi = date.today().isoformat()

    if os.path.exists(FILE_NAME):
        wb = load_workbook(FILE_NAME)
        ws = wb.active
    else:
        wb = Workbook()
        ws = wb.active
        ws.append(["Data", "Gusto", "Impasti", "Pacchi 400g", "Resa"])

    ws.append([oggi, gusto, impasti, pacchi, resa])
    wb.save(FILE_NAME)

    return True, f"Dati salvati: {gusto} - Resa: {resa}"


# Test
print("🧪 Test Applicazione Taralli")
print("="*50)

# Rimuovi file precedente se esiste
if os.path.exists(FILE_NAME):
    os.remove(FILE_NAME)

# Test 1: Dati validi
print("\n✅ Test 1: Salvataggio dati validi")
success, msg = salva_dati("Classici", "10", "25")
print(f"   Risultato: {success} - {msg}")
assert success, "Errore nel salvataggio"

# Test 2: Dati validi (diversi)
print("✅ Test 2: Salvataggio secondo prodotto")
success, msg = salva_dati("al Rosmarino", "8", "20")
print(f"   Risultato: {success} - {msg}")
assert success, "Errore nel salvataggio"

# Test 3: Dati mancanti
print("✅ Test 3: Verifica campo vuoto")
success, msg = salva_dati("", "10", "25")
print(f"   Risultato: {success} - {msg}")
assert not success, "Dovrebbe fallire con campo vuoto"

# Test 4: Dati non numerici
print("✅ Test 4: Verifica dati non numerici")
success, msg = salva_dati("Piccanti", "abc", "25")
print(f"   Risultato: {success} - {msg}")
assert not success, "Dovrebbe fallire con dati non numerici"

# Verifica file creato
print("\n✅ Test 5: Verifica file Excel creato")
assert os.path.exists(FILE_NAME), "File Excel non creato"
print(f"   File '{FILE_NAME}' creato correttamente")

# Verifica contenuto
print("✅ Test 6: Verifica contenuto file")
wb = load_workbook(FILE_NAME)
ws = wb.active
print(f"   Numero righe: {ws.max_row}")
assert ws.max_row == 3, "Dovrebbe avere 3 righe (header + 2 dati)"
print(f"   Contenuto: {list(ws.values)}")

print("\n" + "="*50)
print("✅ TUTTI I TEST PASSATI!")
print(f"📊 File Excel '{FILE_NAME}' pronto all'uso")
