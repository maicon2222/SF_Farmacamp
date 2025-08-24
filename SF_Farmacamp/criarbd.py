# Importando funcionalidades do banco de dados que será utilizado, no Caso SQLite
import sqlite3 as lite

# Criando a conexão com o Banco de Dados SQlite
con = lite.connect('dados.db') #criado a variavel "con" que vai receber a conxão do meu banco que dei o nome de "dados.db"

# Criando a tabela de categorias (Comandos SQL)
with con:
    cur = con.cursor()
    cur.execute("CREATE TABLE Categoria(id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT)")
    

# Criando a tabela de receitas
with con:
    cur = con.cursor()
    cur.execute("CREATE TABLE Receitas(id INTEGER PRIMARY KEY AUTOINCREMENT, categoria TEXT, adicionado_em DATE, valor DECIMAL)")


# Tabela de gastos
with con:
    cur = con.cursor()
    cur.execute("CREATE TABLE Gastos(id INTEGER PRIMARY KEY AUTOINCREMENT, categoria TEXT, retirado_em DATE, valor DECIMAL)")

    