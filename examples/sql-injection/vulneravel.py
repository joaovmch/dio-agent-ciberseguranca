"""Exemplo VULNERÁVEL de login, para estudo em laboratório local.

NÃO use este código em produção. Ele tem duas falhas de propósito:
1. Monta a consulta SQL concatenando a entrada do usuário (SQL Injection).
2. Guarda a senha em texto puro.

O banco é criado em memória (":memory:"): nada é gravado em disco e nada
acessa a rede.
"""

import sqlite3


def criar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (username TEXT UNIQUE, password TEXT)")
    # Falha 2: senha em texto puro.
    conexao.execute("INSERT INTO usuarios VALUES ('admin', 'senha-forte-123')")
    conexao.commit()
    return conexao


def fazer_login(conexao, usuario, senha):
    # Falha 1: a entrada vira parte do comando SQL.
    query = (
        "SELECT 1 FROM usuarios "
        f"WHERE username = '{usuario}' AND password = '{senha}' LIMIT 1"
    )
    resultado = conexao.execute(query).fetchone()
    return resultado is not None


if __name__ == "__main__":
    conexao = criar_banco()
    casos = [
        ("senha correta", "admin", "senha-forte-123"),
        ("senha errada", "admin", "chute"),
        ("SQL Injection", "admin' --", "qualquer coisa"),
    ]
    for nome, usuario, senha in casos:
        status = "PERMITIDO" if fazer_login(conexao, usuario, senha) else "negado"
        print(f"{nome:15} usuario={usuario!r:14} -> {status}")
