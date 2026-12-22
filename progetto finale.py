import sqlite3
import pandas as pd

# 1. Leggi il CSV
df = pd.read_csv("laureati_voto.csv", sep=None, engine="python")

# 2. Importa i dati in SQLite3
conn = sqlite3.connect("dati.db")
df.to_sql("laureati", conn, if_exists="replace", index=False)

# 3. Controllo veloce dei dati
print("Totale righe:", len(df))
print(df.head())

conn.close()