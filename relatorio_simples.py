"""
Automação de Relatório de Vendas (versão simples)
--------------------------------------------------
Lê uma planilha bruta de vendas (vendas.xlsx) e gera automaticamente
um resumo consolidado (relatorio_vendas.xlsx) com o total vendido
por produto, por região e por mês.

Uso:
    python relatorio_automatico.py
"""

import pandas as pd

ARQUIVO_ENTRADA = "vendas.xlsx"
ARQUIVO_SAIDA = "relatorio_vendas.xlsx"


def main():
    # 1. Ler os dados brutos
    print("Lendo dados...")
    df = pd.read_excel(ARQUIVO_ENTRADA)
    df["Data"] = pd.to_datetime(df["Data"])
    df["Mes"] = df["Data"].dt.to_period("M").astype(str)

    # 2. Consolidar os dados (somar o total vendido em cada categoria)
    print("Consolidando dados...")
    por_produto = df.groupby("Produto")["Total"].sum().sort_values(ascending=False)
    por_regiao = df.groupby("Regiao")["Total"].sum().sort_values(ascending=False)
    por_mes = df.groupby("Mes")["Total"].sum()

    faturamento_total = df["Total"].sum()
    ticket_medio = df["Total"].mean()

    # 3. Exportar o resumo para um novo arquivo Excel
    print("Gerando relatório...")
    with pd.ExcelWriter(ARQUIVO_SAIDA) as writer:
        por_produto.reset_index().to_excel(writer, sheet_name="Por Produto", index=False)
        por_regiao.reset_index().to_excel(writer, sheet_name="Por Região", index=False)
        por_mes.reset_index().to_excel(writer, sheet_name="Por Mês", index=False)

    print(f"\nFaturamento total: R$ {faturamento_total:,.2f}")
    print(f"Ticket médio: R$ {ticket_medio:,.2f}")
    print(f"Relatório salvo em: {ARQUIVO_SAIDA}")


if __name__ == "__main__":
    main()
