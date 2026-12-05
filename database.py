import sqlite3

conn = sqlite3.connect('clinica_dental.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS servicios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    costo REAL NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS pacientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    telefono TEXT
)
''')

conn.commit()
conn.close()
