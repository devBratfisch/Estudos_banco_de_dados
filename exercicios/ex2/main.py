"""Desafio prático — Exibindo Usuários
Vamos continuar o exercício da aula passada!

Agora, além de cadastrar usuários, você vai permitir que o programa liste e filtre os registros salvos no banco de dados.

🧩 Crie um menu com as seguintes opções
🟢 1 — Adicionar usuários
Faz o mesmo que o código anterior.

O programa entra em loop pedindo nome, idade e email.

O cadastro termina quando o campo nome for deixado em branco.

🔵 2. Exibir usuários
Essa opção será dividida em subcomandos numéricos, todos acessíveis direto pelo menu principal:

2 — Mostrar todos os usuários em ordem alfabética

2.1 — Mostrar apenas usuários menores de idade

2.2 — Mostrar apenas usuários maiores de idade

Exemplo de ideia para o menu:

1 - Adicionar usuários
2 - Mostrar todos (A-Z)
2.1 - Mostrar menores de idade
2.2 - Mostrar maiores de idade
0 - Sair"""

import sqlite3

conexao = sqlite3.connect("exercicios/ex2/bancoEx2.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios(
    nome TEXT NOT NULL,
    idade INTEGER NOT NULL,
    email TEXT NOT NULL UNIQUE
)
""")


def adicionarUsuario():
    nome = input("Qual seu nome completo? ").strip().title()
    idade = int(input("Qual a sua idade? "))
    email = input("Qual o seu email? ")

    cursor.execute(
        "INSERT INTO usuarios (nome, idade, email) VALUES (?, ?, ?)",
        (nome, idade, email)
    )

    conexao.commit()
    print("Usuário cadastrado!\n")


def mostrarTodos():
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()

    for usuario in usuarios:
        nome, idade, email = usuario
        print(f"Usuário: {nome}\nIdade: {idade}\nEmail: {email}\n")


def mostrarMenores():
    cursor.execute("SELECT * FROM usuarios WHERE idade < 18")
    menores = cursor.fetchall()

    for menor in menores:
        nome, idade, email = menor
        print(f"Nome: {nome}\nIdade: {idade}\nEmail: {email}\n")


def mostrarMaiores():
    cursor.execute("SELECT * FROM usuarios WHERE idade >= 18")
    maiores = cursor.fetchall()

    for maior in maiores:
        nome, idade, email = maior
        print(f"Nome: {nome}\nIdade: {idade}\nEmail: {email}\n")

def editarUsuario():
    usuarioDesejado = input("Qual o nome do usuario que deseja alterar?")
    mudancaDesejada = int(input("Qual campo deseja alterar? (1. Nome\n2. Idade\n3. Email)"))
    match mudancaDesejada:
        case 1: 
            novoNome = input("Qual o novo nome de usuário? ")
            cursor.execute(f"UPDATE usuarios SET nome = {novoNome}")
            conexao.commit()
        case 2:
            novaIdade = int(input("Qual é a nova idade? "))
            cursor.execute(f"UPDATE usuarios SET nome = {novaIdade}")
            conexao.commit()
        case 3:
            novoEmail = input("Insira o novo email: ")
            cursor.execute(f"UPDATE usuarios SET nome = {novoEmail}")
            conexao.commit()

while True:

    opcao = int(input("""
=== BEM VINDO ===
1. Adicionar usuário
2. Ver todos os usuários
3. Ver maiores de idade
4. Ver menores de idade
5. Sair
Escolha: 
"""))

    match opcao:
        case 1:
            adicionarUsuario()

        case 2:
            mostrarTodos()

        case 3:
            mostrarMaiores()

        case 4:
            mostrarMenores()

        case 5:
            break

        case _:
            print("Opção inválida\n")