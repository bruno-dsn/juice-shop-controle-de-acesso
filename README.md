# Segurança web • Quem pode consultar o pedido?

O contexto de loja do OWASP Juice Shop me levou a uma pergunta de desenvolvimento seguro. Depois do login, como garantir que um cliente consulte apenas os próprios pedidos?

É um modelo independente de autorização em Python, com dados inventados. Não há conexão, exploração nem teste direto do Juice Shop. A captura mostra a execução da política local.

![Resultado do laboratório 6 em Python](resultado.png)

## Como praticar

Baixe o projeto em **Code → Download ZIP**, extraia a pasta e abra um terminal dentro dela. Use Python 3.10 ou mais recente. No Windows, se necessário, troque `python` por `py`. No Linux ou macOS, use `python3`.

```bash
python lab.py
python testes.py
```

O primeiro comando de execução imprime a análise e atualiza [resultado.html](resultado.html). Abra o arquivo salvo no navegador, filtre a tabela e clique na pergunta para conferir a explicação. O segundo verifica a amostra original. Para começar sem instalar nada, abra diretamente o HTML baixado.

## A regra em português

**Autenticação** verifica quem está usando o sistema. **Autorização** decide se aquela identidade pode realizar uma ação sobre um objeto específico. Neste exercício, a ação é ler e o objeto é um pedido.

1. No arquivo [lab.py](lab.py), encontre `pode_ler`. A função recebe a sessão que o servidor já validou e o pedido recuperado de uma fonte confiável. O cliente não decide o próprio identificador nem o dono do pedido.
2. Se faltar sessão ou pedido, o acesso é negado. O identificador deve ser texto preenchido e a sessão precisa estar ativa.
3. Compare o identificador do cliente com o dono cadastrado. Uma sessão válida de outra pessoa deve receber uma negativa.
4. Antes de rodar o programa, cubra a última coluna de `CASOS` e preveja as seis decisões. Compare sua resposta com a coluna “Obtido”.
5. Execute os testes. Há também verificações para um pedido inexistente e para uma sessão sem identificador.

| Situação | Resultado esperado | Motivo |
|---|---|---|
| Bia com o próprio pedido | Permitir | Sessão ativa e titular correto |
| Rui com o pedido da Bia | Negar | Conta diferente |
| Sem sessão | Negar | Identidade não confirmada |
| Sessão expirada | Negar | A sessão perdeu validade |
| Sem dono cadastrado | Negar | Não dá para confirmar a titularidade |
| Usuário e dono vazios | Negar | Dados ausentes não são identidade válida |

## O que mudaria em um sistema de verdade?

O servidor precisaria aplicar a autorização a cada requisição e evitar devolver os dados em caso de negativa. Esconder um botão no navegador não toma essa decisão. A função didática não implementa login, sessão real, banco de dados nem permissões administrativas.

## Agora mude uma coisa

Acrescente este caso à lista `CASOS` antes do colchete final e execute novamente.

```python
('Pedido do Rui', {'id':'rui','ativa':True}, {'dono':'rui'}, True),
```

O painel passa a mostrar sete casos conformes. O resultado confirma que a regra não depende de um único nome de cliente.

## O que aprendi com o exemplo

Uma política que nega tudo pode passar em todos os testes negativos. Preciso também mostrar que uma pessoa autorizada consegue usar o sistema. Em uma entrevista, eu explicaria por que os dois tipos de teste são necessários.

### Para conferir

[OWASP • Projeto Juice Shop](https://owasp.org/www-project-juice-shop/) · [OWASP • Princípios de autorização](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

[Voltar ao portfólio de Bruno Nunes](https://github.com/bruno-dsn)

