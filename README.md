# SF_Farmacamp - Sistema Financeiro

## 📋 Descrição

O **SF_Farmacamp** é um sistema de controle financeiro desenvolvido em Python com interface gráfica Tkinter. O sistema permite gerenciar receitas, despesas e categorias de gastos de forma intuitiva e visual, com gráficos e relatórios em tempo real.

## ✨ Funcionalidades

### 💰 Gestão Financeira
- **Receitas**: Registro de entradas financeiras com data e valor
- **Despesas**: Controle de gastos organizados por categorias
- **Categorias**: Sistema flexível para organizar tipos de despesas
- **Saldo**: Cálculo automático do saldo disponível

### 📊 Visualizações
- **Gráfico de Barras**: Comparação visual entre receitas, despesas e saldo
- **Gráfico de Pizza**: Distribuição percentual das despesas por categoria
- **Barra de Progresso**: Percentual da receita restante
- **Tabela de Transações**: Lista completa de todas as movimentações

### 🔧 Operações
- **Inserir**: Adicionar novas receitas, despesas e categorias
- **Excluir**: Remover transações específicas
- **Editar**: Modificar dados existentes
- **Filtrar**: Visualizar dados por período ou categoria

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**: Linguagem principal
- **Tkinter**: Interface gráfica nativa do Python
- **SQLite**: Banco de dados local
- **Matplotlib**: Criação de gráficos e visualizações
- **Pillow (PIL)**: Manipulação de imagens
- **tkcalendar**: Widget de calendário para seleção de datas

## 📦 Instalação

### Pré-requisitos
- Python 3.6 ou superior
- pip (gerenciador de pacotes Python)

### Passos de Instalação

1. **Clone ou baixe o projeto**
   ```bash
   git clone [URL_DO_REPOSITORIO]
   cd SF_Farmacamp
   ```

2. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```
   
   Ou instale manualmente:
   ```bash
   pip install pillow matplotlib tkcalendar pandas
   ```

3. **Configure o banco de dados**
   ```bash
   python criarbd.py
   ```

4. **Execute o sistema**
   ```bash
   python main.py
   ```

## 🚀 Como Usar

### Primeira Execução
1. Execute `criarbd.py` para criar o banco de dados
2. Execute `main.py` para iniciar o sistema
3. Crie categorias para suas despesas (ex: Alimentação, Transporte, etc.)

### Uso Diário
1. **Adicionar Receita**: Selecione a data e informe o valor
2. **Adicionar Despesa**: Escolha a categoria, data e valor
3. **Visualizar Relatórios**: Os gráficos se atualizam automaticamente
4. **Gerenciar Dados**: Use a tabela para visualizar e excluir transações

### Interface
- **Frame Superior**: Logo e título do sistema
- **Frame Central**: Gráficos, resumo financeiro e tabela de transações
- **Frame Inferior**: Formulários para inserção de dados

## 📁 Estrutura do Projeto

```
SF_Farmacamp/
├── main.py              # Arquivo principal da aplicação
├── view.py              # Lógica de banco de dados e consultas
├── criarbd.py           # Script para criação do banco de dados
├── dados.db             # Banco de dados SQLite
├── pips_install.py      # Script de instalação de dependências
├── logo_temporario_farmacamp.png    # Logo da aplicação
├── icone_botao_adicionar.png        # Ícone para botões de adicionar
└── icone_botao_excluir.png          # Ícone para botões de excluir
```

## 🗄️ Banco de Dados

O sistema utiliza SQLite com três tabelas principais:

- **Categoria**: Armazena tipos de despesas
- **Receitas**: Registra entradas financeiras
- **Gastos**: Controla saídas financeiras

## 🎨 Personalização

### Cores
O sistema utiliza um esquema de cores personalizável definido no arquivo `main.py`:
- `co0` a `co10`: Paleta de cores principal
- `colors`: Cores para gráficos

### Imagens
- Substitua os arquivos PNG para personalizar a interface
- Mantenha as dimensões originais para melhor compatibilidade

## 🔍 Solução de Problemas

### Erros Comuns
1. **"ModuleNotFoundError"**: Execute `pip install [nome_do_modulo]`
2. **"Database locked"**: Feche outras instâncias do sistema
3. **Interface não carrega**: Verifique se todas as dependências estão instaladas

### Dependências Faltantes
Se alguma biblioteca não estiver disponível, execute:
```bash
pip install pillow matplotlib tkcalendar pandas
```

## 📈 Recursos Futuros

- [ ] Exportação de relatórios em PDF/Excel
- [ ] Backup automático do banco de dados
- [ ] Múltiplas contas/usuários
- [ ] Notificações de vencimentos
- [ ] Integração com APIs bancárias
- [ ] Relatórios mensais/anuais

## 🤝 Contribuição

Para contribuir com o projeto:

1. Faça um fork do repositório
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

## 👨‍💻 Desenvolvedor

- **Nome**: [Maicon]
- **Email**: [maiconpinheirov3@gmail.com]
- **Projeto**: SF_Farmacamp

## 📞 Suporte

Para dúvidas, sugestões ou problemas:
- Abra uma issue no repositório
- Entre em contato através do email: [SEU_EMAIL]

---

**SF_Farmacamp** - Controle financeiro simples e eficiente! 💰📊
