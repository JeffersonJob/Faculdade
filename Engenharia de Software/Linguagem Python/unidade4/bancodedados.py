import sqlite3 as sql

conm = sql.connect('exemplo.db') # Conexão com o banco de dados (ou criação, se não existir)
cursor = conm.cursor() # Criação de um cursor para executar comandos SQL
create_table = '''CREATE TABLE IF NOT EXISTS Produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    preco REAL NOT NULL,
    estoque INTEGER
)''' # Comando SQL para criar a tabela Produtos

cursor.execute(create_table) # Executa o comando de criação da tabela
conm.commit() # Salva as mudanças no banco de dados

conm.close() # Fecha a conexão com o banco de dados 


conm = sql.connect('exemplo.db') # Reabre a conexão com o banco de dados
cursor = conm.cursor() # Criação de um cursor para executar comandos SQL
novo_produto = ('Caneta', 1.50, 100)

inserir_produto = 'INSERT INTO Produtos (nome, preco, estoque) VALUES (?, ?, ?)' # Comando SQL para inserir um novo produto

cursor.execute(inserir_produto, novo_produto) # Executa o comando de inserção do novo produto
conm.commit() # Salva as mudanças no banco de dados 
conm.close() # Fecha a conexão com o banco de dados

print("Produto inserido com sucesso!")

conm = sql.connect('exemplo.db') # Reabre a conexão com o banco de dados
cursor = conm.cursor() # Criação de um cursor para executar comandos SQL   
selecionar_todos = 'SELECT * FROM Produtos' # Comando SQL para selecionar todos os produtos
cursor.execute(selecionar_todos) # Executa o comando de seleção
produtos = cursor.fetchall() # Busca todos os resultados da consulta
for produto in produtos:
    print(produto) # Imprime cada produto
conm.close() # Fecha a conexão com o banco de dados

conm = sql.connect('exemplo.db') # Reabre a conexão com o banco de dados
cursor = conm.cursor() # Criação de um cursor para executar comandos SQL

novo_preco = 2.00
nome_produto = 'Caneta'

atualizar_produto = 'UPDATE Produtos SET preco = ? WHERE nome = ?' # Comando SQL para atualizar o preço de um produto
cursor.execute(atualizar_produto, (novo_preco, nome_produto)) # Executa o comando de atualização
conm.commit() # Salva as mudanças no banco de dados 
conm.close() # Fecha a conexão com o banco de dados