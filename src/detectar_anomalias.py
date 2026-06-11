import pandas as pd
from sklearn.ensemble import IsolationForest

# Carregar dados
df = pd.read_csv("dados/transacoes.csv")

# Modelo de detecção
modelo = IsolationForest(
    contamination=0.01,
    random_state=42
)

# Treinamento
df["anomalia"] = modelo.fit_predict(
    df[["valor"]]
)

# Traduzindo resultado
df["status"] = df["anomalia"].map({
    1: "Normal",
    -1: "Suspeita"
})

# Salvar resultado
df.to_csv(
    "dados/resultado.csv",
    index=False
)

print("\nTransações suspeitas encontradas:\n")

print(
    df[df["status"] == "Suspeita"]
)