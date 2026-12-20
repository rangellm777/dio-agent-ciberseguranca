"""
AVISO: Código intencionalmente vulnerável APENAS para uso em laboratório local
(banco SQLite em memória, sem rede e sem dados reais).
Use para o primeiro teste de detecção no DIO Agent; a versão corrigida está em labs/app.py.
"""

import sqlite3


def init_db():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT)"
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password) VALUES ('admin', 'SenhaLabForte123')"
    )
    conn.commit()
    return conn


def login(conn, username, password):
    cursor = conn.cursor()
    # Vulnerável: concatenação direta permite SQL Injection
    query = f"SELECT id FROM usuarios WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    return cursor.fetchone() is not None


if __name__ == "__main__":
    conexao = init_db()
    user = input("Usuário: ")
    pwd = input("Senha: ")
    if login(conexao, user, pwd):
        print("Acesso concedido (ambiente de laboratório).")
    else:
        print("Credenciais inválidas.")
    conexao.close()
