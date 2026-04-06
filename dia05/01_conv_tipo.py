# %%

import pandas as pd 

# %%

df = pd.read_csv("../date/clientes.csv", sep = ";")
df
# %%

df["qtdePontos"].astype(float).astype(str)

# %%

pd.to_datetime(df["DtCriacao"])

# %%

replace = { "0000-00-00 00:00:00.000": "2024-02-01 09:00:00.000",}

df["DtCriacao"] = pd.to_datetime(df["DtCriacao"]).replace(replace)

# %%

df["DtCriacao"].dt.month
# %%
