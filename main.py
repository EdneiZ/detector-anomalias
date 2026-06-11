import os

print("=== DETECTOR DE ANOMALIAS ===\n")

print("1. Gerando dados...")
os.system("python src/gerar_dados.py")

print("\n2. Detectando anomalias...")
os.system("python src/detectar_anomalias.py")

print("\n3. Gerando gráfico...")
os.system("python src/visualizar.py")

print("\nProjeto executado com sucesso!")