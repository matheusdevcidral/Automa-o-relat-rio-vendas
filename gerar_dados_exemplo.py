"""
Gera uma planilha de vendas fictícia (vendas.xlsx) para simular
o tipo de arquivo bruto que a empresa normalmente receberia
(ex: exportado de um sistema de vendas ou ERP).

Rode este script uma vez para criar o arquivo de entrada:
    python gerar_dados_exemplo.py
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

random.seed(42)
np.random.seed(42)

produtos = [
    "Notebook Gamer", "Mouse Sem Fio", "Teclado Mecânico",
    "Monitor 24''", "Headset", "Webcam Full HD",
    "SSD 480GB", "Cadeira Gamer", "Placa de Vídeo", "Memória RAM 8GB"
]

regioes = ["Sul", "Sudeste", "Nordeste", "Centro-Oeste", "Norte"]
vendedores = ["Ana", "Bruno", "Carla", "Diego", "Elisa"]

data_inicio = datetime(2026, 1, 1)
linhas = []

for _ in range(500):
    dias_aleatorios = random.randint(0, 180)
    data_venda = data_inicio + timedelta(days=dias_aleatorios)
    produto = random.choice(produtos)
    preco_base = {
        "Notebook Gamer": 4500, "Mouse Sem Fio": 80, "Teclado Mecânico": 250,
        "Monitor 24''": 700, "Headset": 150, "Webcam Full HD": 180,
        "SSD 480GB": 220, "Cadeira Gamer": 900, "Placa de Vídeo": 2200,
        "Memória RAM 8GB": 160
    }[produto]

    quantidade = random.randint(1, 5)
    preco_unitario = round(preco_base * random.uniform(0.9, 1.1), 2)

    linhas.append({
        "Data": data_venda.strftime("%Y-%m-%d"),
        "Produto": produto,
        "Regiao": random.choice(regioes),
        "Vendedor": random.choice(vendedores),
        "Quantidade": quantidade,
        "Preco_Unitario": preco_unitario,
        "Total": round(quantidade * preco_unitario, 2)
    })

df = pd.DataFrame(linhas)
df.to_excel("vendas.xlsx", index=False)
print(f"Arquivo 'vendas.xlsx' gerado com {len(df)} registros de vendas.")
