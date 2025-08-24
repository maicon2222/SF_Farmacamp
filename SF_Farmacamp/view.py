# Importando funcionalidades do banco de dados que será utilizado, no Caso SQLite
import sqlite3 as lite
import pandas as pd

# Criando a conexão com o Banco de Dados SQlite
con = lite.connect('dados.db') #criado a variavel "con" que vai receber a conxão do meu banco que dei o nome de "dados.db"



#Funções de Iserções------------------------------------------------------------------------------------------------

# Inserir Categorias (SLQ) em forma de função(def) onde "i é o parametro que vai ser recebido, no caso "Alimentação"
def inserir_categoria(i):
    with con:
        cur = con.cursor()
        query = "INSERT INTO Categoria (nome) VALUES (?)" # VALUES recebe ? pois nao sabe o dado que vai receber
        cur.execute(query, i)
                    
#inserir_categoria(["Alimentação"])

# Inserir Receitas (SLQ) em forma de função(def) onde "i é o parametro que vai ser recebido.
def inserir_receita(i):
    with con:
        cur = con.cursor()
        query = "INSERT INTO Receitas (categoria, adicionado_em, valor) VALUES (?,?,?)"
        cur.execute(query, i)
        
# Inserir Gatos (SLQ) em forma de função(def) onde "i é o parametro que vai ser recebido, no caso "Alimentação"
def inserir_gastos(i):
    with con:
        cur = con.cursor()
        query = "INSERT INTO Gastos (categoria, retirado_em, valor) VALUES (?,?,?)"
        cur.execute(query, i)
        
        
#Funções de Delete------------------------------------------------------------------------------------------------

#Deletar Receitas
def deletar_receitas(i):
    with con:
        cur = con.cursor()
        query = "DELETE FROM Receitas WHERE id=?"
        cur.execute(query, i)
        
#Deletar Gastos
def deletar_gastos(i):
    with con:
        cur = con.cursor()
        query = "DELETE FROM Gastos WHERE id=?"
        cur.execute(query, i)
        
#Funções ver dados------------------------------------------------------------------------------------------------

#Função ver categrias
def ver_categoria():
    lista_itens = []

    with con:
        cur = con.cursor()
        cur.execute("SELECT * FROM Categoria")
        linha = cur.fetchall() #fetchall siginifica buscar todos os dados
        for l in linha: #para cada l em linha
            lista_itens.append(l)  #append significa (acrescentar)
            
    return lista_itens

#Função ver receitas
def ver_receita():
    lista_itens = []

    with con:
        cur = con.cursor()
        cur.execute("SELECT * FROM Receitas")
        linha = cur.fetchall() #fetchall siginifica buscar todos os dados
        for l in linha: #para cada l em linha
            lista_itens.append(l)  #append significa (acrescentar)
            
    return lista_itens

#Função ver Gastos
def ver_gastos():
    lista_itens = []

    with con:
        cur = con.cursor()
        cur.execute("SELECT * FROM Gastos")
        linha = cur.fetchall() #fetchall siginifica buscar todos os dados
        for l in linha: #para cada l em linha
            lista_itens.append(l)  #append significa (acrescentar)
            
    return lista_itens

# Função para dados da tabela
def tabela():
    gastos = ver_gastos()
    receitas = ver_receita()
    
    tabela_lista = []
    
    for i in gastos:
        tabela_lista.append(i)
        
    for i in receitas:
        tabela_lista.append(i)
        
    return tabela_lista

# Função grafico bar
def bar_valores():
    #Valor total da receita
    receitas = ver_receita()
    receitas_listas = []
    
    for i in receitas:
        receitas_listas.append(i[3]) #pegando o valor que é posição 3
        
        
    receita_total = sum(receitas_listas)
    
    #Valor total das despesas
    gastos = ver_gastos()
    gastos_listas = []
    
    for i in gastos:
        gastos_listas.append(i[3]) #pegando o valor que é posição 3
        
        
    gasto_total = sum(gastos_listas)
    
    #Saldo total
    saldo_total = receita_total - gasto_total
       
    return [receita_total, gasto_total, saldo_total]

# função grafico pizza (necessario install pip install pandas)
def pie_valores():
    gastos = ver_gastos()
    tabela_lista = []
    
    for i in gastos:
        tabela_lista.append(i)
        
    dataframe = pd.DataFrame(tabela_lista, columns = ['id', 'categoria', 'Data', 'valor'])
    dataframe = dataframe.groupby('categoria')['valor'].sum()
    
    lista_quantias = dataframe.values.tolist()
    lista_categorias = []
    
    for i in dataframe.index:
        lista_categorias.append(i)
        
    return([lista_categorias, lista_quantias])


# Função grafico percentagem
def percentagem_valor():
    #Valor total da receita
    receitas = ver_receita()
    receitas_listas = []
    
    for i in receitas:
        receitas_listas.append(i[3]) #pegando o valor que é posição 3
        
        
    receita_total = sum(receitas_listas)
    
    #Valor total das despesas
    gastos = ver_gastos()
    gastos_listas = []
    
    for i in gastos:
        gastos_listas.append(i[3]) #pegando o valor que é posição 3
        
        
    gasto_total = sum(gastos_listas)
    
    #Percentagem total
    total = ((receita_total - gasto_total) / receita_total) * 100
       
    return [total]