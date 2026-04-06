# %%

import pandas as pd

df = pd.read_csv("../date/transacoes.csv", sep=';')
df
# %%
df.shape
# %%
df.info(memory_usage='deep')
# %%
df.dtypes
# %%

renamed_columns = {
    "QtdePontos": "qtPontos",
    "DescSistemaOrigem": "SistemaOrigem"
}

#df = df.rename(columns=renamed_columns)
df.rename(columns=renamed_columns, inplace=True)
# %%
df
 # %%

colunas = ["IdCliente","qtPontos"]

df[colunas]
# %%

# SELECT * FROM df
df

# %%
#SELECT idCliente FROM df
df[['IdCliente']]
# %%

# SELECET idCliente, qtPontos FROM df LIMIT 5

df[["IdCliente", "qtPontos"]].tail(5)
# %%

# SELECT IdCliente, IdTransacao, qtPontos
# FROM df
# LIMIT 5

df[["IdCliente","IdTransacao","qtPontos"]].head(5)
# %%

colunas = list(df.columns)
colunas.sort()
colunas

df = df[colunas]
df
# %%
