#!/usr/bin/env python3
"""
Script di installazione per Produzione Taralli
Crea la struttura delle cartelle e installa le dipendenze
"""

import os
import sys
import subprocess
from pathlib import Path

def main():
    print("=" * 50)
    print("Installazione - Produzione Taralli")
    print("=" * 50)
    
    # Installa dipendenze
    print("\n1. Installazione dipendenze...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dipendenze installate")
    except Exception as e:
        print(f"❌ Errore durante l'installazione: {e}")
        return False
    
    # Crea cartella dati
    print("\n2. Creazione struttura cartelle...")
    data_folder = os.path.join(str(Path.home()), "Taralli_Produzione")
    if not os.path.exists(data_folder):
        os.makedirs(data_folder)
        print(f"✅ Cartella creata: {data_folder}")
    else:
        print(f"✅ Cartella esiste già: {data_folder}")
    
    print("\n" + "=" * 50)
    print("Installazione completata!")
    print("=" * 50)
    print(f"\nI dati verranno salvati in: {data_folder}")
    print("\nPer avviare l'applicazione, esegui: python main.py")
    
    return True

if __name__ == "__main__":
    main()
