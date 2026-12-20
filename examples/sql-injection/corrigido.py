"""Exemplo CORRIGIDO de login, para estudo em laboratório local.

Correções em relação a vulneravel.py:
1. Consulta parametrizada: o banco recebe o comando e os valores separados,
   então a entrada do usuário nunca é interpretada como SQL.
2. Senha guardada com scrypt (função lenta, própria para senhas) e salt
   aleatório individual por usuário.
3. Comparação do hash em tempo constante (hmac.compare_digest).

Usa apenas a biblioteca padrão. O banco é criado em memória (":memory:").
"""

import hashlib
import hmac
import secrets
import sqlite3

# Parâmetros do scrypt (custo de CPU/memória). Valores comuns para estudo;
# em produção, ajuste ao seu hardware e revise periodicamente.
SCRYPT_N = 2**14
SCRYPT_R = 8
SCRYPT_P = 1
TAMANHO_SALT = 16


def gerar_hash(senha, salt):
    return hashlib.scrypt(
        senha.encode("utf-8"), salt=salt, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P
    )


# Hash "falso" usado quando o usuário não existe, para que o tempo de
# resposta não revele quais usuários estão cadastrados.
_SALT_FALSO = secrets.token_bytes(TAMANHO_SALT)
_HASH_FALSO = gerar_hash("senha-inexistente", _SALT_FALSO)


def criar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (username TEXT UNIQUE, salt BLOB, password_hash BLOB)"
    )
    conexao.commit()
    return conexao


def cadastrar_usuario(conexao, usuario, senha):
    salt = secrets.token_bytes(TAMANHO_SALT)  # salt individual
    conexao.execute(
        "INSERT INTO usuarios (username, salt, password_hash) VALUES (?, ?, ?)",
        (usuario, salt, gerar_hash(senha, salt)),
    )
    conexao.commit()


def fazer_login(conexao, usuario, senha):
    linha = conexao.execute(
        "SELECT salt, password_hash FROM usuarios WHERE username = ? LIMIT 1",
        (usuario,),
    ).fetchone()

    if linha is None:
        hmac.compare_digest(gerar_hash(senha, _SALT_FALSO), _HASH_FALSO)
        return False

    salt, hash_salvo = linha
    return hmac.compare_digest(gerar_hash(senha, salt), hash_salvo)


if __name__ == "__main__":
    conexao = criar_banco()
    cadastrar_usuario(conexao, "admin", "senha-forte-123")
    casos = [
        ("senha correta", "admin", "senha-forte-123"),
        ("senha errada", "admin", "chute"),
        ("SQL Injection", "admin' --", "qualquer coisa"),
    ]
    for nome, usuario, senha in casos:
        status = "PERMITIDO" if fazer_login(conexao, usuario, senha) else "negado"
        print(f"{nome:15} usuario={usuario!r:14} -> {status}")
