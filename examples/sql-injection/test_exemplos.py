"""Testes locais dos exemplos. Rode nesta pasta com:

    python3 -m unittest -v test_exemplos
"""

import unittest

import corrigido
import vulneravel

PAYLOAD = "admin' --"


class TestVulneravel(unittest.TestCase):
    def setUp(self):
        self.conexao = vulneravel.criar_banco()

    def test_senha_correta_entra(self):
        self.assertTrue(vulneravel.fazer_login(self.conexao, "admin", "senha-forte-123"))

    def test_senha_errada_nao_entra(self):
        self.assertFalse(vulneravel.fazer_login(self.conexao, "admin", "chute"))

    def test_sql_injection_burla_login(self):
        # Demonstra a falha: entra sem saber a senha.
        self.assertTrue(vulneravel.fazer_login(self.conexao, PAYLOAD, "x"))

    def test_senha_em_texto_puro(self):
        (senha,) = self.conexao.execute("SELECT password FROM usuarios").fetchone()
        self.assertEqual(senha, "senha-forte-123")


class TestCorrigido(unittest.TestCase):
    def setUp(self):
        self.conexao = corrigido.criar_banco()
        corrigido.cadastrar_usuario(self.conexao, "admin", "senha-forte-123")

    def test_senha_correta_entra(self):
        self.assertTrue(corrigido.fazer_login(self.conexao, "admin", "senha-forte-123"))

    def test_senha_errada_nao_entra(self):
        self.assertFalse(corrigido.fazer_login(self.conexao, "admin", "chute"))

    def test_sql_injection_bloqueada(self):
        self.assertFalse(corrigido.fazer_login(self.conexao, PAYLOAD, "x"))

    def test_usuario_inexistente_nao_entra(self):
        self.assertFalse(corrigido.fazer_login(self.conexao, "fulano", "x"))

    def test_senha_nao_fica_em_texto_puro(self):
        salt, hash_salvo = self.conexao.execute(
            "SELECT salt, password_hash FROM usuarios"
        ).fetchone()
        self.assertNotIn(b"senha-forte-123", hash_salvo)
        self.assertEqual(len(salt), corrigido.TAMANHO_SALT)

    def test_salt_individual(self):
        # Mesma senha para dois usuários deve gerar salts e hashes diferentes.
        corrigido.cadastrar_usuario(self.conexao, "maria", "senha-forte-123")
        linhas = self.conexao.execute(
            "SELECT salt, password_hash FROM usuarios ORDER BY username"
        ).fetchall()
        self.assertNotEqual(linhas[0][0], linhas[1][0])
        self.assertNotEqual(linhas[0][1], linhas[1][1])


if __name__ == "__main__":
    unittest.main()
