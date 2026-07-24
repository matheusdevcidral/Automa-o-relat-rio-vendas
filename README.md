# Automação de Relatório de Vendas

Script simples em Python que automatiza uma tarefa comum em análise de
dados: pegar uma planilha bruta de vendas e gerar automaticamente um
resumo consolidado, sem precisar montar tabelas manualmente no Excel.

## O que o projeto faz

1. Lê uma planilha de vendas (`vendas.xlsx`) com data, produto, região, valor e quantidade.
2. Soma o total vendido, agrupando por:
   - Produto
   - Região
   - Mês
3. Exporta o resumo para um novo arquivo Excel (`relatorio_vendas.xlsx`),
   com uma aba para cada agrupamento.
4. Exibe no terminal o faturamento total e o ticket médio.

## Tecnologias usadas

- **Python**
- **pandas** — leitura, agrupamento e exportação dos dados

## Como rodar

```bash
pip install pandas openpyxl

# gera uma planilha de vendas fictícia para testar
python gerar_dados_exemplo.py

# gera o relatório automático a partir da planilha
python relatorio_simples.py
```

## Por que este projeto

Consolidar dados de vendas manualmente (somar, filtrar, organizar por
categoria) é uma tarefa repetitiva comum em análise de dados. Este
script automatiza esse processo, entregando o resumo em segundos e
de forma consistente, sem risco de erro manual.
