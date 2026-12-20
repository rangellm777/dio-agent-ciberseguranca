"""
Versão corrigida do laboratório local de login em Python/SQLite (em memória).
Mitiga SQL Injection com consulta parametrizada e evita senha em texto puro com PBKDF2 + salt.
"""

import hashlib
import hmac
import secrets
import sqlite3
from typing import Optional, Tuple


def hash_password(password: str, salt: Optional[bytes] = None) -> Tuple[bytes, bytes]:
    if salt is None:
        salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return salt, digest


def init_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            salt BLOB NOT NULL,
            password_hash BLOB NOT NULL
        )
        """
    )
    salt, pwd_hash = hash_password("SenhaLabForte123")
    cursor.execute(
        "INSERT INTO usuarios (username, salt, password_hash) VALUES (?, ?, ?)",
        ("admin", salt, pwd_hash),
    )
    conn.commit()
    return conn


def login(conn: sqlite3.Connection, username: str, password: str) -> bool:
    cursor = conn.cursor()
    # Seguro: consulta parametrizada separa comando SQL de dados do usuário
    cursor.execute(
        "SELECT salt, password_hash FROM usuarios WHERE username = ?",
        (username,),
    )
    row = cursor.fetchone()
    if row is None:
        return False

    salt, stored_hash = row
    _, candidate_hash = hash_password(password, salt)
    return hmac.compare_digest(candidate_hash, stored_hash)


if __name__ == "__main__":
    conexao = init_db()
    user = input("Usuário: ")
    pwd = input("Senha: ")
    if login(conexao, user, pwd):
        print("Acesso concedido (ambiente de laboratório).")
    else:
        print("Credenciais inválidas.")
    conexao.close()
