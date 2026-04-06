# %%

import pandas as pd

transacoes = pd.read_csv("../date/transacoes.csv", sep = ";")
transacoes.head()

# %%
transacoes.groupby(by=["IdCliente"]).count()

# %%
transacoes.groupby(by=["IdCliente"],as_index=False)[["IdTransacao"]].count()

# %%
# qtde_transacoes
# total_pontos
# pontos / transacoes

summary = (transacoes.groupby(by=["IdCliente"], as_index=False)
          .agg({"IdTransacao": ['count'],
                "QtdePontos":['sum', 'mean']}))

summary

# %%
summary[("QtdePontos","mean")]

# %%

summary.columns = ["IdCliente","QtdePontos", "totalPontos", "avgPontos" ]
summary
# %%
