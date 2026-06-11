import pandas as pd
import numpy as np

np.random.seed(42)

transacoes_normais = np.random.normal(
    loc=500,
    scale=100,
    size=1000
)

anomalias = np.array([
    5000,
    7500,
    10000,
    12000,
    15000
])

valores = np.concatenate([
    transacoes_normais,
    anomalias
])

df = pd.DataFrame({
    "valor": valores
})

df.to_csv(
    "dados/transacoes.csv",
    index=False
)

print("Arquivo gerado com sucesso!")