import sqlite3

conn = sqlite3.connect("dados.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS formulario (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    empresa TEXT,
    cpf INTEGER,
    cliente TEXT,
    compra TEXT,
    telefone INTEGER,
    data_compra DATE,
    valor INTEGER,
    valor_abatido INTEGER
)
""")

conn.commit()
conn.close()
