# %%
#06.04 - Quem teve mais transações de Streak?

import pandas as pd

# %%

transacoes = pd.read_csv("../../date/transacoes.csv", sep = ";")
transacoes.head()

# %%
transacao_produto = pd.read_csv("../../date/transacao_produto.csv",sep = ";")
transacao_produto.head()

# %%
produtos = pd.read_csv("../../date/produtos.csv", sep = ";")
produtos.head()

# %%

cliente_transacao_produto = transacoes.merge(
    transacao_produto, 
    on="IdTransacao", 
    how="left"
)[["IdTransacao","IdCliente", "IdProduto"]]

df_full = cliente_transacao_produto.merge(
    produtos,
    on=["IdProduto"],
    how="left",
)

df_full = df_full[df_full["DescNomeProduto"]=="Presença Streak"]

(df_full.groupby(by=["IdCliente"])["IdTransacao"]
        .count()
        .sort_values(ascending=False)
        .head(1)
)

# %%

produtos = produtos[produtos["DescNomeProduto"] == "Presença Streak"]

(transacoes.merge(transacao_produto, on="IdTransacao", how="left")
           .merge(produtos, on =["IdProduto"], how="right")
           .groupby(by="IdCliente")["IdTransacao"]
           .count()
           .sort_values(ascending=False)
           .head(1)

)