import sqlite3

conexao = sqlite3.connect("exercicios/bancoEx1.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
               nome TEXT NOT NULL,
               idade INTEGER NOT NULL,
               email TEXT NOT NULL UNIQUE)
""")
while True:
    nome = input("Qual o seu nome? ")
    if nome == "":
        break
    idade = int(input("Qual a sua idade? "))
    email = input("Qual o seu email? ")
    cursor.execute(f"INSERT INTO usuarios (nome, idade, email) VALUES ('{nome}' , '{idade}' , '{email}')")
    conexao.commit()