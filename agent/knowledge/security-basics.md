# Fundamentos de Segurança da Informação

Base de conhecimento usada pela skill `vulnerability-analysis`.

## Vulnerabilidade

Uma vulnerabilidade é uma fraqueza em um sistema, aplicação, configuração ou processo que pode ser explorada para causar um comportamento indesejado.

## Ameaça

Uma ameaça é uma causa potencial de um incidente: algo ou alguém que pode explorar uma vulnerabilidade, de forma intencional ou acidental.

## Risco

Risco é a chance de uma ameaça explorar uma vulnerabilidade e o dano que isso causaria. Na prática, ele é avaliado pela combinação entre:

- Probabilidade: quão provável é que a falha seja explorada;
- Impacto: qual o dano caso ela seja explorada.

Severidade (baixa, média, alta, crítica) é o resultado dessa combinação, e não a probabilidade sozinha.

## Princípios de Segurança

### Confidencialidade

Garantir que apenas pessoas e sistemas autorizados tenham acesso à informação.

### Integridade

Garantir que informações não sejam alteradas ou destruídas de forma não autorizada.

### Disponibilidade

Garantir que informações e sistemas estejam acessíveis a quem é autorizado, quando necessário.

## Boas práticas

- Manter sistemas atualizados;
- Utilizar autenticação forte;
- Aplicar o princípio do menor privilégio;
- Monitorar eventos;
- Realizar backups;
- Corrigir vulnerabilidades conhecidas.

## Exemplo: SQL Injection

Acontece quando a entrada do usuário é concatenada diretamente em uma consulta SQL. A entrada passa a ser interpretada como parte do comando, e não como dado.

- **Correção:** consultas parametrizadas (o banco recebe o comando e os valores separadamente).
- Exemplos de laboratório em `examples/sql-injection/`.

## Armazenamento de senhas

Senhas nunca devem ser guardadas em texto puro nem com hash rápido e sem salt (como MD5 ou SHA-256 puros).

- Use uma função de derivação lenta, própria para senhas (scrypt, Argon2, bcrypt ou PBKDF2).
- Use um salt aleatório e individual por usuário.
- Compare valores em tempo constante (em Python, `hmac.compare_digest`).

## Autorização para testes

Só teste sistemas que são seus ou para os quais você tem autorização explícita, de preferência por escrito e com escopo definido. Testar sistemas de terceiros sem permissão pode ter consequências legais (no Brasil, por exemplo, o art. 154-A do Código Penal trata da invasão de dispositivo informático) e viola termos de uso. Este agente não faz análise jurídica: em caso de dúvida, a orientação é não testar e buscar a autorização ou um profissional da área.
