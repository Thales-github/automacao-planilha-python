-- Estrutura usada pelo importar_produtos.py.
-- Reproduz a tabela que já existe no banco aula_python.

CREATE DATABASE IF NOT EXISTS aula_python;
USE aula_python;

CREATE TABLE IF NOT EXISTS produto (
    id            INT(11)        NOT NULL AUTO_INCREMENT PRIMARY KEY,
    sku           VARCHAR(100)   NULL,
    nome          VARCHAR(150)   NULL,
    preco         DECIMAL(10,2)  NULL,
    quantidade    INT(11)        NULL,
    ativo         TINYINT(1)     NULL,
    data_cadastro DATETIME       NULL DEFAULT current_timestamp()
);
