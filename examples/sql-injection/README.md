# Laboratório: SQL Injection e armazenamento de senhas

Exemplos para estudo **exclusivamente local**. Os scripts usam um banco SQLite em memória: não gravam arquivos, não acessam a rede e não se conectam a nenhum sistema de terceiros.

| Arquivo | O que mostra |
|---------|--------------|
| `vulneravel.py` | Login que concatena a entrada na consulta SQL e guarda a senha em texto puro. **Não use em produção.** |
| `corrigido.py` | Consulta parametrizada, senha com scrypt e salt individual, comparação em tempo constante. |
| `test_exemplos.py` | Testes que comprovam a falha no vulnerável e o bloqueio no corrigido. |

Requisito: Python 3.6 ou superior (só biblioteca padrão).

## Como rodar

Dentro desta pasta:

```bash
python3 vulneravel.py
python3 corrigido.py
python3 -m unittest -v test_exemplos
```

## O que observar

No `vulneravel.py`, o usuário `admin' --` entra sem saber a senha. A consulta montada fica assim:

```sql
SELECT 1 FROM usuarios WHERE username = 'admin' --' AND password = '...' LIMIT 1
```

O `--` inicia um comentário em SQL, então a verificação da senha é descartada.

No `corrigido.py`, o mesmo texto é tratado como um nome de usuário comum (que não existe), e o acesso é negado.

## Por que a correção funciona

- **Consulta parametrizada (`?`):** o comando e os valores chegam separados ao banco. A entrada nunca vira código SQL.
- **scrypt + salt individual:** se o banco vazar, as senhas não aparecem, e senhas iguais geram hashes diferentes.
- **`hmac.compare_digest`:** compara em tempo constante, sem revelar pelo tempo de resposta quantos bytes coincidiram.

## Relação com o MITRE ATT&CK

Este laboratório trata de uma **fraqueza no código**. O MITRE ATT&CK descreve **comportamentos de adversários**. São coisas diferentes, que se conectam em um cenário real.

| | SQL Injection | T1190 — Exploit Public-Facing Application |
|---|---|---|
| Catálogo | CWE (Common Weakness Enumeration) | MITRE ATT&CK |
| Identificador | CWE-89 | T1190, na tática Initial Access (Acesso Inicial) |
| Descreve | O tipo de erro no software: a entrada do usuário não é neutralizada e passa a ser interpretada como comando SQL | A ação do adversário: explorar uma falha em uma aplicação exposta à internet para obter acesso inicial ao ambiente |
| Pergunta que responde | "Que defeito existe no código?" | "O que o atacante está fazendo?" |
| Como se corrige ou detecta | No código: consultas parametrizadas, validação de entrada | No ambiente: correção de aplicações expostas, WAF, monitoramento e resposta a incidentes |

### Quando a associação com T1190 se aplica

A associação **depende do contexto**. Uma SQL Injection só corresponde a T1190 quando as duas condições abaixo são verdadeiras:

1. A aplicação vulnerável está **exposta publicamente** (por exemplo, um site ou uma API acessível pela internet).
2. A falha é **explorável** nesse ambiente e é usada para obter acesso inicial.

Uma SQL Injection em um sistema interno, acessível só depois que o atacante já entrou na rede, não é acesso inicial e não seria mapeada como T1190.

Este laboratório **não** é um caso de T1190. Os scripts rodam localmente, com banco em memória, sem rede e sem exposição. Ele mostra a fraqueza (CWE-89) que, em uma aplicação pública real, poderia ser explorada com essa técnica.

### Referências oficiais

- MITRE ATT&CK, T1190 — Exploit Public-Facing Application: https://attack.mitre.org/techniques/T1190/
- CWE-89, Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection'): https://cwe.mitre.org/data/definitions/89.html

## Relação com `agent/app.py`

O `agent/app.py` foi mantido como está. Ele já usa consulta parametrizada (corrige o SQL Injection), mas ainda compara a senha em texto puro. O `corrigido.py` mostra a versão completa.

## Regra de ouro

Pratique apenas em código e sistemas que são seus ou para os quais você tem autorização explícita.
