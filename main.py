import sqlite3 

conexao = sqlite3.connect("meuBanco.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE produtos(
               id INTEGER PRIMARY KEY,
               nome TEXT NOT NULL UNIQUE,
               preco REAL NOT NULL)""")
conexao.commit()