
# Importação de bibliotecas e recursos
from pathlib import Path
from openpyxl import load_workbook
import mysql.connector

# caminho do arquivo excel que contém os produtos
PLANILHA = Path(__file__).with_name("produtos.xlsx")

# dados de conexão com nosso banco de dados
CONEXAO = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "aula_python",
}

# comando sql que salva os produtos no banco de dados
SQL_GRAVA_PRODUTO = """
INSERT INTO produto (sku, nome, preco, quantidade, ativo, data_cadastro)
VALUES (%s, %s, %s, %s, %s, %s)
"""

# buscamos dados da planilha e salvamos na variável linhas
planilha = load_workbook(PLANILHA, data_only=True)
aba = planilha["produtos"]
linhas = list(aba.iter_rows(min_row=2, values_only=True))
planilha.close()


conexao = mysql.connector.connect(**CONEXAO)
cursor = conexao.cursor()

inseridos = 0

for sku, nome, preco, quantidade, ativo, data_cadastro in linhas:
    dados = (sku, nome, preco, quantidade, ativo, data_cadastro)

    cursor.execute(SQL_GRAVA_PRODUTO, dados)
    inseridos += 1

conexao.commit()
conexao.close()

print(f"{inseridos} produtos inseridos em sistema!")