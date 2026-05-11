-- 1. Criação do Banco de Dados
CREATE DATABASE db;

-- 2. Selecionar o banco para uso
USE db;

-- 3. Criação da Tabela
CREATE TABLE tb_produtos (
    id_produto        INT(9) PRIMARY KEY AUTO_INCREMENT,
    descricao_produto VARCHAR(60) NOT NULL,
    categoria         VARCHAR(25),
    valor_compra      DECIMAL(10,2),
    lucro_obtido      DECIMAL(10,2),
    valor_venda       DECIMAL(10,2)
);