# Importando a biblioteca de interface padrão do python tkinter
from tkinter import *
from tkinter import Tk
from tkinter import ttk
from tkinter import messagebox

# Importando Pillow para manipulação de imagems frontend
# para manipulação de imagens é necessario instalar o "pip install pillow" no seu computador via cmd prompt
from PIL import Image, ImageTk

# Importando funcionalidade barra de progresso do Tkinter
from tkinter.ttk import Progressbar

# Importando MatPlotlib, Biblioteca Python para criação de gráficos e visualizações de dados, especialmente em 2D. Ela é amplamente utilizada para criar gráficos estáticos, interativos e animados, e é conhecida pela sua flexibilidade e facilidade de uso. Para usar deve-se instalar em seu computador no prompt cmd "pip install matplotlib"
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from matplotlib.figure import Figure

#Importando o tkcalendar e é necessario instalar em seu computador no prompt cmd "pip install tkcalendar"
from tkcalendar import Calendar, DateEntry
from datetime import date

#Importando Funções da VIEW
from view import inserir_categoria, ver_categoria, inserir_receita, inserir_gastos, tabela, deletar_gastos, deletar_receitas, bar_valores, pie_valores, percentagem_valor



################# cores ###############
co0 = "#2e2d2b"  
co1 = "#feffff"  
co2 = "#4fa882"  
co3 = "#38576b"  
co4 = "#403d3d"   
co5 = "#e06636"   
co6 = "#038cfc"   
co7 = "#3fbfb9"   
co8 = "#263238"   
co9 = "#e9edf5"
co10 = "#FFFF00"  

colors = ['#5588bb', '#66bbbb','#99bb55', '#ee9944', '#444466', '#bb5555']

# criando janela
janela = Tk()
janela.title()
janela.geometry('900x650')
janela.configure(background=co9)
janela.resizable(width=FALSE, height=FALSE) # impede que a janela seja maximizada ou minimizada, mantem sempre o mesmo tamanho

style = ttk.Style(janela)
style.theme_use("clam")


# criando frames(separações) dos "containers" para divisao da tela CSS
frameCima = Frame(janela, width=1043, height=50, bg=co1, relief="flat")
frameCima.grid(row=0, column=0)

# criando frames(separações) dos "containers" para divisao da tela CSS
frameMeio = Frame(janela, width=1043, height=361, bg=co1, pady=20,  relief="raised")
frameMeio.grid(row=1, column=0, pady=1, padx=0, sticky=NSEW)

# criando frames(separações) dos "containers" para divisao da tela CSS
frameBaixo = Frame(janela, width=1043, height=300, bg=co1, relief="flat")
frameBaixo.grid(row=2, column=0, pady=0, padx=10, sticky=NSEW)

# criando frame do grafico pie pizza
frameGPizza = Frame(frameMeio, width=580, height=250, bg=co2)
frameGPizza.place(x=415, y=5)


# Configurando estilo frame de Cima
# para manipulação de imagens é necessario instalar o "pip install pillow" no seu computador via cmd prompt

# acessando imagem do logo e preparando suas configurações
app_image = Image.open('logo_temporario_farmacamp.png')
app_image = app_image.resize((45,45)) #Alterando o tamanho da imagem para 45x45
app_image = ImageTk.PhotoImage(app_image)

#Definindo a configuração da label GRID
app_logo = Label(frameCima, image=app_image, text=" ADM CAIXA Financeiro", width=900, compound=LEFT, padx=5, relief=RAISED, anchor=NW, font=('Verdana 20 bold'), bg=co1, fg=co4 )
app_logo.place(x=0, y=0)

#Definindo variavel tree como global
global tree

#Função inserir categoria
def inserir_categoria_b():
    nome = entry_categoria.get()
    
    lista_inserir = [nome]
    
    for i in lista_inserir:
        if i=='':
            messagebox.showerror('Erro', 'Preencha todos os campos')
            return
    #Passando a lista para a função inserir gastos presente na view
    inserir_categoria(lista_inserir)
    
    messagebox.showinfo('Sucesso', 'Dados Inseridos com sucesso')
    
    #Deletando os valores atuais da entry da posição 0 ate o final
    entry_categoria.delete(0,'end')
    
    #pegando os valores da categorias
    categorias_funcao = ver_categoria()
    categoria = []
    
    for i in categorias_funcao:
        categoria.append(i[1])#posicao 1 da categoria
        
    # atualizando a lista de categorias
    combo_categoria_despesas['values'] = (categoria)
    
#Função Inserir Receitas
def inserir_receitas_b():
    nome = 'Receita'
    data = entry_calendario_receitas.get()
    quantia = entry_valor_receitas.get()
    
    lista_inserir = [nome, data, quantia]

    for i in lista_inserir:
        if i=='':
            messagebox.showerror('Erro', 'Preencha todos os campos')
            return
        
    #chamando a função inserir receita, presente na view
    inserir_receita(lista_inserir)

    messagebox.showinfo('Sucesso', 'Dados Inseridos com sucesso')
    
    entry_calendario_receitas.delete(0,'end')
    entry_valor_receitas.delete(0,'end')
    
    # Atualizando dados
    mostrar_renda()
    porcentagem()
    grafico_bar()
    resumo()
    grafico_pie()
        
#Função Inserir Despesas
def inserir_despesas_b():
    nome = combo_categoria_despesas.get()
    data = entry_calendario_despesas.get()
    quantia = entry_valor_despesas.get()
    
    lista_inserir = [nome, data, quantia]

    for i in lista_inserir:
        if i=='':
            messagebox.showerror('Erro', 'Preencha todos os campos')
            return
        
    #chamando a função inserir receita, presente na view
    inserir_gastos(lista_inserir)

    messagebox.showinfo('Sucesso', 'Dados Inseridos com sucesso')
    
    combo_categoria_despesas.delete(0,'end')
    entry_calendario_despesas.delete(0,'end')
    entry_valor_despesas.delete(0,'end')
    
    # Atualizando dados
    mostrar_renda()
    porcentagem()
    grafico_bar()
    resumo()
    grafico_pie()
    
# Função deletar   
def deletar_dados():
    try:
        treev_dados = tree.focus() #permite pegar o dado selecionado na tabela
        treev_dicionario = tree.item(treev_dados) #transforma o dado selecionado em focus e transforma em dicionario
        treev_lista = treev_dicionario['values'] #pegando os valores da treev_dicionario
        valor = treev_lista[0] #pegando o id que é posição zero da lista treev_lista e armazenndo em valor   
        nome = treev_lista[1]
        
        if nome == 'Receita':
            deletar_receitas([valor])
            messagebox.showinfo('Sucesso', 'Os dados foram delado com sucesso')
            
            # Atualizando dados
            mostrar_renda()
            porcentagem()
            grafico_bar()
            resumo()
            grafico_pie()
        
        else:
            deletar_gastos([valor])
            messagebox.showinfo('Sucesso', 'Os dados foram delado com sucesso')
            
            # Atualizando dados
            mostrar_renda()
            porcentagem()
            grafico_bar()
            resumo()
            grafico_pie()
    
    except IndexError:
        messagebox.showerror('Erro', 'Selecione um dos dados da tabela')       
            
             
#Configurações da barra de porcetagem

#função porcentagem
def porcentagem():
    label_nome = Label(frameMeio, text="Porcetagem da Receita restante", height=1, anchor=NW, font=('Verdana 12'), bg=co1, fg=co4) #definindo configurações do texto
    label_nome.place(x=7, y=5)#definindo localização do texto
    
    style = ttk.Style()
    style.theme_use('default')
    style.configure("black.Horizontal.TProgressbar", background='#daed6b') #configurando a variavel style usando a propriedade black.Horizontal.TProgressbar
    style.configure("Tprogressbar", thickness=25) #configurando a variavel style falando que o Progressbar tera o largura 25
    barra_progresso = Progressbar(frameMeio, length=180, style='black.Horizontal.TProgressbar') #definindo configuração da barra usando o estilo black.Horizontal.TProgressbar criado acima
    
    barra_progresso.place(x=10, y=35) #definindo localização da barra
    barra_progresso['value'] = percentagem_valor()[0]
    
    valor = percentagem_valor()[0]
    
    label_porcentagem = Label(frameMeio, text="{:,.2f}%".format(valor), anchor=NW, font=('Verdana 12'), bg=co1, fg=co4) #definindo configurações do texto
    label_porcentagem.place(x=200, y=35)#definindo localização do texto


# Função para grafico bars Vertical
def grafico_bar():
    lista_categorias = ['Renda', 'Despesas', 'Saldo']
    lista_valores = bar_valores()  
    
    #faça figura e atribua objetos de eixo
    figura = plt.Figure(figsize=(4, 3.45), dpi=60)
    ax = figura.add_subplot(111)
    #ax.autoscale(enable=True, axis='both', tight=None)

    ax.bar(lista_categorias, lista_valores,  color=colors, width=0.9)
    #create a list to collect the plt.patches data

    c = 0
    #set individual bar lables using above list
    for i in ax.patches:
        #get_x pulls left or right; get_height pushes up or down
        ax.text(i.get_x()-.001, i.get_height()+.5,
                str("{:,.0f}".format(lista_valores[c])), fontsize=17, fontstyle='italic',  verticalalignment='bottom',color='dimgrey')
        c += 1

    ax.set_xticklabels(lista_categorias,fontsize=16)

    ax.patch.set_facecolor('#ffffff')
    ax.spines['bottom'].set_color('#CCCCCC')
    ax.spines['bottom'].set_linewidth(1)
    ax.spines['right'].set_linewidth(0)
    ax.spines['top'].set_linewidth(0)
    ax.spines['left'].set_color('#CCCCCC')
    ax.spines['left'].set_linewidth(1)

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.tick_params(bottom=False, left=False)
    ax.set_axisbelow(True)
    ax.yaxis.grid(False, color='#EEEEEE')
    ax.xaxis.grid(False)

    canva = FigureCanvasTkAgg(figura, frameMeio)
    canva.get_tk_widget().place(x=10, y=70)
        
# Função do Resumo de gastos e receita

def resumo():
    valor = bar_valores()
    
    l_linha = Label(frameMeio, text="", width=215, height=1, anchor=NW, font=('Arial 1'), bg='#545454')
    l_linha.place(x=309, y=52)
    l_sumario = Label(frameMeio, text="Total Renda Mensal      ".upper(), anchor=NW, font=('Verdana 12'), bg=co1, fg='#83a9e6')
    l_sumario.place(x=309, y=35)
    l_sumario = Label(frameMeio, text="R$ {:,.2f}".format(valor[0]), anchor=NW, font=('Arial 17'), bg=co1, fg='#545454')
    l_sumario.place(x=309, y=70)
    
    l_linha = Label(frameMeio, text="", width=215, height=1, anchor=NW, font=('Arial 1'), bg='#545454')
    l_linha.place(x=309, y=132)
    l_sumario = Label(frameMeio, text="Total Despesas Mensal   ".upper(), anchor=NW, font=('Verdana 12'), bg=co1, fg='#83a9e6')
    l_sumario.place(x=309, y=115)
    l_sumario = Label(frameMeio, text="R$ {:,.2f}".format(valor[1]), anchor=NW, font=('Arial 17'), bg=co1, fg='#545454')
    l_sumario.place(x=309, y=150)
    
    l_linha = Label(frameMeio, text="", width=215, height=1, anchor=NW, font=('Arial 1'), bg='#545454')
    l_linha.place(x=309, y=207)
    l_sumario = Label(frameMeio, text="Total Saldo de Caixa      ".upper(), anchor=NW, font=('Verdana 12'), bg=co1, fg='#83a9e6')
    l_sumario.place(x=309, y=190)
    l_sumario = Label(frameMeio, text="R$ {:,.2f}".format(valor[2]), anchor=NW, font=('Arial 17'), bg=co1, fg='#545454')
    l_sumario.place(x=309, y=220)
    

    
# Funcao grafico pie (pizza)
def grafico_pie():
    #faça figura e atribua objetos de eixo
    figura = plt.Figure(figsize=(5, 3), dpi=90)
    ax = figura.add_subplot(111)

    lista_valores = pie_valores()[1]
    lista_categorias = pie_valores()[0]

    #only "explode" the 2nd slice (i.e. 'Hogs')

    explode = []
    for i in lista_categorias:
        explode.append(0.05)

    ax.pie(lista_valores, explode=explode, wedgeprops=dict(width=0.2), autopct='%1.1f%%', colors=colors,shadow=True, startangle=90)
    ax.legend(lista_categorias, loc="center right", bbox_to_anchor=(1.55, 0.50))

    canva_categoria = FigureCanvasTkAgg(figura, frameGPizza)
    canva_categoria.get_tk_widget().grid(row=0, column=0)
    
    
porcentagem() 
grafico_bar()
resumo()
grafico_pie()
   
   
   
#Criando frames dentro do frame baixo
frame_renda = Frame(frameBaixo, width=300, height=250, bg=co1)
frame_renda.grid(row=0, column=0)

frame_operacoes = Frame(frameBaixo, width=220, height=250, bg=co1)
frame_operacoes.grid(row=0, column=1, padx=5)

frame_configuracoes = Frame(frameBaixo, width=220, height=250, bg=co1)
frame_configuracoes.grid(row=0, column=2, padx=5)


#tabela renda mensal
app_tabela = Label(frameMeio, text="Tabela Receita e Despesas", anchor=NW, font=('Verdana 12'), bg=co1, fg=co4)
app_tabela.place(x=5, y=309)

# função para mostrar renda no 3 frame
def mostrar_renda():
    #criando uma visualização em árvore com barras de rolagem duplas
    tabela_head = ['#Id','Categoria','Data','Quantia']
    #lista de intens relacionados a lista head
    lista_itens = tabela()
    
    #definindo que a tabela seja global para poder ser usada em outras funções
    global tree

    #configurações do scroll da tabela. Esta linha de código Python cria um widget Treeview (tabela) dentro da interface gráfica, com algumas configurações específicas. tree = ttk.Treeview(frame_renda, selectmode="extended", columns=tabela_head, show="headings") cria uma tabela dentro do widget frame_renda, permitindo a seleção múltipla de linhas através do atributo selectmode="extended", definindo as colunas da tabela com base em tabela_head e exibindo os cabeçalhos das colunas com show="headings".
    tree = ttk.Treeview(frame_renda, selectmode="extended",columns=tabela_head, show="headings")
    
    #vertical scrollbar
    vsb = ttk.Scrollbar(frame_renda, orient="vertical", command=tree.yview)
    
    #horizontal scrollbar
    hsb = ttk.Scrollbar(frame_renda, orient="horizontal", command=tree.xview)

    #Configurando scroll
    tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

    #Configurando o posicionamento da Tabela no frame
    tree.grid(column=0, row=0, sticky='nsew') #Um Tree Grid é um componente de interface gráfica que visualiza dados hierárquicos em formato tabular, com a capacidade de expandir e contrair nós (filhos de um nó pai) para facilitar a navegação em estruturas complexas. É ideal para exibir informações que possuem um relacionamento tipo "pai-filho", como árvores de diretórios, estruturas organizacionais ou hierarquias de produtos. 
    vsb.grid(column=1, row=0, sticky='ns') #Em Python, vsb.grid() é um método utilizado no Tkinter, a biblioteca para criar interfaces gráficas, para posicionar widgets em uma grade de linhas e colunas. Ele organiza os widgets, definindo a posição de cada um em uma célula específica da grade. Em resumo, vsb.grid() no Tkinter é usado para organizar e posicionar widgets em uma grade, facilitando a criação de interfaces gráficas mais complexas e estruturadas. 
    hsb.grid(column=0, row=1, sticky='ew') #Em Python, hsb.grid provavelmente se refere ao método grid() utilizado na biblioteca Tkinter para criar uma interface gráfica com widgets organizados em uma grade. Este método permite posicionar widgets em linhas e colunas, definindo a sua posição na janela. 

    #Posicionando os dados dentro da tabela
    hd=["center","center","center", "center"]
    h=[30,100,100,100] # Definindo o tamanho/largura de cada campo (ID, Categoria, Data, Quantia)
    n=0

    #Criando um laço de repetção para para incluir os intes na tabela
    for col in tabela_head:
        tree.heading(col, text=col.title(), anchor=CENTER)
        #ajuste a largura da coluna para a string do cabeçalho
        tree.column(col, width=h[n],anchor=hd[n])
        
        n+=1

    for item in lista_itens:
        tree.insert('', 'end', values=item)

mostrar_renda()

#Descrição despesas---------------------------------------
label_descricao = Label(frame_operacoes, text="Insira novas despesas", height=1, anchor=NW, font=('Verdana 10 bold'), bg=co1, fg=co4)
label_descricao.place(x=10, y=10)

#Descrição categoria despesas
label_categoria = Label(frame_operacoes, text="Categoria", height=1, anchor=NW, font=('Ivy 10 '), bg=co1, fg=co4)
label_categoria.place(x=10, y=40)

#Pegando categorias
categoria_funcao = ver_categoria()
categoria = []

#Criando o laco de repetição para adicionar categorias
for i in categoria_funcao:
    categoria.append(i[1])#categoria é posicao 1 por isso deve se pegar a posição 1 e nao a zero que seria o id
   
#Criando o combo box da categoria 
combo_categoria_despesas = ttk.Combobox(frame_operacoes, width=10, font=('Ivy 10'))
combo_categoria_despesas['values'] = (categoria)
combo_categoria_despesas.place(x=110, y=41)   

#Criando a Label Despesas
label_calendario_despesas = Label(frame_operacoes, text="Data", height=1, anchor=NW, font=('Ivy 10 '), bg=co1, fg=co4)
label_calendario_despesas.place(x=10, y=70)
#Criando o campo calendario selecionavel
entry_calendario_despesas = DateEntry(frame_operacoes, width=12, background='darkblu', foreground='white', borderwidth=2, year=2025)
entry_calendario_despesas.place(x=110 , y=71)

# Descrição Valor
label_valor_despesas = Label(frame_operacoes, text="Quantia Total", height=1, anchor=NW, font=('Ivy 10 '), bg=co1, fg=co4)
label_valor_despesas.place(x=10, y=100)
#Criando o campo quantia total
entry_valor_despesas = Entry(frame_operacoes, width=14, justify='left', relief='solid')
entry_valor_despesas.place(x=110, y=101)


# Botao Inserir Despesas
img_add_despesas = Image.open('icone_botao_adicionar.png')
img_add_despesas = img_add_despesas.resize((17,17)) #Alterando o tamanho da imagem para 17x17
img_add_despesas = ImageTk.PhotoImage(img_add_despesas)
#Criando o botao ADICIONAR
botao_inserir_despesas = Button(frame_operacoes, command=inserir_despesas_b, image=img_add_despesas, text=" Adicionar".upper(), width=80, compound=LEFT, anchor=NW, font=('Ivy 7 bold'), bg=co1, fg=co0, overrelief=RIDGE)
botao_inserir_despesas.place(x=110, y=131)


# Botao Excluir
label_excluir = Label(frame_operacoes, text="Excluir Ação", height=1, anchor=NW, font=('Ivy 10 bold'), bg=co1, fg=co4)
label_excluir.place(x=10, y=190)

img_delete = Image.open('icone_botao_excluir.png')
img_delete = img_delete.resize((17,17)) #Alterando o tamanho da imagem para 17x17
img_delete = ImageTk.PhotoImage(img_delete)
#Criando o botao EXCLUIR
botao_deletar = Button(frame_operacoes, command=deletar_dados, image=img_delete, text=" Deletar".upper(), width=80, compound=LEFT, anchor=NW, font=('Ivy 7 bold'), bg=co1, fg=co0, overrelief=RIDGE)
botao_deletar.place(x=110, y=190)


#Descrição Receitas---------------------

label_descricao = Label(frame_configuracoes, text="Insira novas receitas", height=1, anchor=NW, font=('Verdana 10 bold'), bg=co1, fg=co4)
label_descricao.place(x=10, y=10)

#Criando a Label Receitas
label_calendario_receitas = Label(frame_configuracoes, text="Data", height=1, anchor=NW, font=('Ivy 10 '), bg=co1, fg=co4)
label_calendario_receitas.place(x=10, y=40)
#Criando o campo calendario selecionavel
entry_calendario_receitas = DateEntry(frame_configuracoes, width=12, background='darkblu', foreground='white', borderwidth=2, year=2025)
entry_calendario_receitas.place(x=110 , y=41)

# Descrição Valor
label_valor_receitas = Label(frame_configuracoes, text="Quantia Total", height=1, anchor=NW, font=('Ivy 10 '), bg=co1, fg=co4)
label_valor_receitas.place(x=10, y=70)
#Criando o campo quantia total
entry_valor_receitas = Entry(frame_configuracoes, width=14, justify='left', relief='solid')
entry_valor_receitas.place(x=110, y=71)

# Botao Inserir Receitas
img_add_receitas = Image.open('icone_botao_adicionar.png')
img_add_receitas = img_add_receitas.resize((17,17)) #Alterando o tamanho da imagem para 17x17
img_add_receitas = ImageTk.PhotoImage(img_add_receitas)
#Criando o botao ADICIONAR
botao_inserir_receitas = Button(frame_configuracoes, command=inserir_receitas_b, image=img_add_receitas, text=" Adicionar".upper(), width=80, compound=LEFT, anchor=NW, font=('Ivy 7 bold'), bg=co1, fg=co0, overrelief=RIDGE)
botao_inserir_receitas.place(x=110, y=111)

#Operação nova categoria
label_descricao = Label(frame_configuracoes, text="Categoria", height=1, anchor=NW, font=('Ivy 10 bold'), bg=co1, fg=co4)
label_descricao.place(x=10, y=160)
#Criando o campo categoria
entry_categoria = Entry(frame_configuracoes, width=14, justify='left', relief='solid')
entry_categoria.place(x=110, y=160)

# Botao Inserir Categoria
img_add_categoria = Image.open('icone_botao_adicionar.png')
img_add_categoria = img_add_categoria.resize((17,17)) #Alterando o tamanho da imagem para 17x17
img_add_categoria = ImageTk.PhotoImage(img_add_categoria)
#Criando o botao ADICIONAR categoria
botao_inserir_categorias = Button(frame_configuracoes, command=inserir_categoria_b, image=img_add_categoria, text=" Adicionar".upper(), width=80, compound=LEFT, anchor=NW, font=('Ivy 7 bold'), bg=co1, fg=co0, overrelief=RIDGE)
botao_inserir_categorias.place(x=110, y=190)


janela.mainloop() #janela fica sempre aberta até que seja fechada manualmente