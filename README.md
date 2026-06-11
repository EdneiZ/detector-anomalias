# Detector de Anomalias em Transações Financeiras

## Sobre o Projeto

Projeto desenvolvido para identificar transações financeiras suspeitas utilizando Machine Learning.

O sistema utiliza o algoritmo Isolation Forest para detectar automaticamente comportamentos fora do padrão em um conjunto de transações.

## Tecnologias Utilizadas

* Python 3.14
* Pandas
* NumPy
* Scikit-Learn
* Matplotlib

## Estrutura do Projeto

```text
detector-anomalias/
│
├── dados/
│   ├── transacoes.csv
│   └── resultado.csv
│
├── graficos/
│   └── anomalias.png
│
├── src/
│   ├── gerar_dados.py
│   ├── detectar_anomalias.py
│   └── visualizar.py
│
├── main.py
├── requirements.txt
└── README.md
```

## Como Executar

Instalar dependências:

```bash
pip install -r requirements.txt
```

Executar o projeto:

```bash
python main.py
```

## Resultado

O modelo identifica transações suspeitas e gera um gráfico destacando os registros considerados anômalos.

<img width="915" height="469" alt="image" src="https://github.com/user-attachments/assets/61cd1c67-b38e-4ddd-b754-7eb270e9cfa4" />

