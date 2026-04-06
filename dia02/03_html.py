# %%

import pandas as pd
import requests

url = "https://pt.wikipedia.org/wiki/Unidades_federativas_do_Brasil"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

dfs = pd.read_html(response.text)
dfs
# %%

df_uf = dfs[1]
df_uf.to_csv("ufs.csv",sep=";",index=False)
# %%
