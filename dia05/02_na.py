# %%

import pandas as pd

clientes = pd.read_csv("../date/clientes.csv", sep = ";")
clientes

# %%

clientes.dropna(how="all")

# %%

df = pd.DataFrame(
    {
        "nome": ["Téo", None, "Nah", "Marcio"],
        "idade": [None, None, 43, 42],
        "salario": [3453, 4324, None, 5423],
    }
)

# df
df.dropna(how="all", subset=["idade","nome"])

# %%

df["idade"] = df["idade"].fillna(0)
df

# %%

df.fillna({"nome": "algum", "idade": 0})

# %%
medias = df[['idade', 'salario']].mean()
df.fillna(medias)

# %%

df["idade"].fillna(df["idade"].mean()).mean()