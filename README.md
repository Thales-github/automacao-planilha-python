# Importador de produtos (Excel → MySQL)

Lê a planilha `produtos.xlsx` e grava os dados na tabela `produto` do banco `aula_python`.
O script **não cria** o banco nem a tabela: isso é feito uma vez, pelo SQL abaixo.

## 1. Requisitos

- Python 3.10 ou superior
- XAMPP com o módulo **MySQL** iniciado (porta 3306)

## 2. Instalar as dependências

```bash
pip install openpyxl mysql-connector-python
```

## 3. Criar o banco e a tabela

No phpMyAdmin (http://localhost/phpmyadmin/), aba **SQL**, cole o conteúdo de
`criar_tabela.sql` e execute. Resumo da estrutura:

| Coluna | Tipo | Vem da planilha |
|---|---|---|
| `id` | INT AUTO_INCREMENT, chave primária | gerado pelo banco |
| `sku` | VARCHAR(100) | `sku` |
| `nome` | VARCHAR(150) | `nome` |
| `preco` | DECIMAL(10,2) | `preco` |
| `quantidade` | INT | `estoque` |
| `ativo` | TINYINT(1) | `ativo` |
| `data_cadastro` | DATETIME | `data_cadastro` |

## 4. Conferir a conexão

No `importar_produtos.py`, o bloco `CONEXAO` precisa bater com o seu servidor.
No XAMPP o root vem **sem senha**:

```python
CONEXAO = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "aula_python",
}
```

## 5. Rodar

Com `produtos.xlsx` na mesma pasta do script:

```bash
python importar_produtos.py
```

Saída esperada:

```
10 produtos inseridos
```

## 6. Conferir no banco

```sql
SELECT * FROM produto ORDER BY sku;
```

## Como funciona

- A aba **produtos** tem uma linha por produto; a aba **especificação** documenta o tipo de cada coluna no banco.
- O script faz um `INSERT` simples por linha, sem atualizar nada.
- Tudo roda em uma única transação: se uma linha falhar, nada é gravado (`rollback`).
- Como a coluna `sku` **não** tem restrição `UNIQUE`, rodar o script duas vezes grava os
  mesmos produtos de novo, em duplicata. Para reimportar do zero, limpe a tabela antes:

```sql
TRUNCATE TABLE produto;
```

## Erros comuns

| Mensagem | Causa |
|---|---|
| `Not enough parameters for the SQL statement` | há mais marcadores `%s` no texto do SQL do que valores enviados — inclusive os escritos dentro de comentários `--` |
| `Access denied for user 'root'` | senha errada em `CONEXAO` (no XAMPP, é vazia) |
| `Unknown database 'aula_python'` | o passo 3 não foi executado |
| `Table 'aula_python.produto' doesn't exist` | o `CREATE TABLE` não foi executado |
| `Unknown column 'x' in 'field list'` | o nome da coluna no `INSERT` não existe na tabela |
| `No module named 'openpyxl'` | o passo 2 não foi executado |
| `Can't connect to MySQL server` | o módulo MySQL do XAMPP está parado |
