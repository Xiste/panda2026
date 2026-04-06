# 🐼 Ensinando Pandas — Téo Me Why

Repositório com os estudos e exercícios realizados durante o curso **"Ensinando Pandas"**, ministrado por **Téo Calvo** no Instituto Aaron Swartz (março de 2025).

---

## 🧠 Sobre o Curso

Curso gratuito voltado para iniciantes em Python que querem aprender a manipular e analisar dados com a biblioteca Pandas. O ambiente utilizado foi **Anaconda + Visual Studio Code** com a extensão **Jupyter Notebook**, usando o dataset do sistema de pontos do canal TeoMeWhy.

**Dataset:** [kaggle.com/datasets/teocalvo/teomewhy-loyalty-system](https://www.kaggle.com/datasets/teocalvo/teomewhy-loyalty-system)  
**Repositório do curso:** [github.com/TeoMeWhy/pandas-2025](https://github.com/TeoMeWhy/pandas-2025)

---

## 📚 Conteúdo Aprendido

### 1. Principais Objetos do Pandas

- `pd.Series()` — estrutura unidimensional, equivalente a uma coluna
- `pd.DataFrame()` — estrutura bidimensional, equivalente a uma tabela
- Criação de Series e DataFrames a partir de listas

### 2. Importando Arquivos com Pandas

- `pd.read_csv()` — leitura de arquivos CSV
- `pd.read_excel()` — leitura de arquivos XLSX
- `pd.read_parquet()` — leitura de arquivos Parquet
- `df.to_csv()` — escrita de DataFrames em CSV

### 3. Navegando pelos Dados

- Informações básicas do DataFrame: `.shape`, `.info()`, `.describe()`
- Tipos de colunas: `.dtypes`
- Navegação por linhas e colunas: `.iloc[]`, `.loc[]`
- Renomeando colunas: `.rename()`

### 4. Filtrando Dados

- Filtros com condições lógicas: `df[df["coluna"] > valor]`
- Múltiplas condições com `&` (e) e `|` (ou)
- Filtros com `.isin()` e `.str.contains()`

### 5. Transformações e Remoções

- Criação de novas colunas a partir de operações
- Ordenação de dados: `.sort_values()`
- Conversão de tipos: `.astype()`
- Aplicando funções em linhas e colunas: `.apply()`
- Removendo duplicatas: `.drop_duplicates()`
- Trabalhando com valores nulos: `.isna()`, `.fillna()`, `.dropna()`
- Substituição de valores: `.replace()`

### 6. GroupBy — Agregando Dados

- Agrupamento de dados: `.groupby()`
- Funções de agregação: `.sum()`, `.mean()`, `.count()`, `.max()`, `.min()`, `.var()`
- O método `.agg()` para múltiplas agregações simultâneas
- Agregações personalizadas com funções próprias

### 7. Cruzamento de Dados

- `pd.merge()` — equivalente ao JOIN do SQL, cruzando tabelas por chaves
- `pd.concat()` — equivalente ao UNION do SQL, empilhando DataFrames

### 8. Manipulações Adicionais

- `.stack()` e `.unstack()` — pivotagem de índices
- `.pivot_table()` — criação de tabelas dinâmicas
- `.explode()` — expandir listas dentro de células em múltiplas linhas

### 9. Conectando com Bancos SQL

- Importando dados de um banco SQLite com `pd.read_sql()`
- Executando queries SQL diretamente no Python
- Escrevendo DataFrames de volta para o banco com `.to_sql()`

---

## 🛠️ Tecnologias

- **Python** — linguagem principal
- **Pandas** — manipulação e análise de dados
- **Anaconda** — gerenciamento de ambiente
- **Visual Studio Code** — editor
- **Jupyter Notebook** — execução interativa de código
- **SQLite** — banco de dados utilizado nos exercícios

---

## 🏋️ Exercícios Praticados

- Leitura e escrita de arquivos CSV com formatação correta
- Navegação e inspeção de DataFrames
- Filtragem de clientes por plataforma, pontos e datas
- Criação de colunas derivadas e aplicação de funções matemáticas (log, multiplicação)
- Identificação de clientes com maior/menor saldo de pontos
- Seleção da primeira transação diária de cada cliente
- Agrupamentos com estatísticas descritivas por usuário
- Cálculo de médias, variâncias e máximos por grupo

---

## 📖 Referências

- [Documentação oficial do Pandas](https://pandas.pydata.org/docs/)
- [Comunidade TeoMeWhy](https://comunidade.teomewhy.org)
- [Canal TeoMeWhy no YouTube](https://youtube.com/@teomewhy)

---

*Curso ministrado por Téo Calvo — Instituto Aaron Swartz | Março 2025*  
*Licença: CC BY-NC-SA 4.0*