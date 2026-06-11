import pandas as pd
import matplotlib.pyplot as plt

# Carregar resultado
df = pd.read_csv("dados/resultado.csv")

# Separar dados
normais = df[df["status"] == "Normal"]
suspeitas = df[df["status"] == "Suspeita"]

# Criar gráfico
plt.figure(figsize=(12, 6))

plt.scatter(
    normais.index,
    normais["valor"],
    label="Normal"
)

plt.scatter(
    suspeitas.index,
    suspeitas["valor"],
    label="Suspeita"
)

plt.title("Detecção de Anomalias em Transações")
plt.xlabel("Transação")
plt.ylabel("Valor")

plt.legend()
plt.grid(True)

# Salvar imagem
plt.savefig(
    "graficos/anomalias.png",
    dpi=300,
    bbox_inches="tight"
)

print("Gráfico salvo em graficos/anomalias.png")

plt.show()