# Cálculo de Lucro de Empresa

Script em Python que calcula o lucro, a margem de lucro e o tempo de contrato de uma empresa a partir de valores de faturamento e custo.

Projeto desenvolvido durante meus estudos de Lógica de Programação, como prática de variáveis, tipos de dados e operações aritméticas em Python.

## O que o programa faz

A partir de valores fixos de **faturamento** e **custo**, o script calcula:

- Lucro da empresa (faturamento − custo)
- Margem de lucro (lucro ÷ faturamento)
- Tempo de contrato convertido em anos e meses
- Indicador booleano se houve lucro no período

## Exemplo de saída

```
faturamento foi de 1000
o custo foi de  400.45
o lucro foi de 599.55
a margem de lucro foi de 0.6
tempo em anos e 16
tempo em meses e 2
teve lucro True
```

## Conceitos praticados

- Variáveis e tipos de dados (`int`, `float`, `bool`)
- Operações aritméticas (soma, subtração, divisão, módulo)
- Formatação de saída com f-strings
- Conversão de tipos (`int()`) e arredondamento (`round()`)

## Como executar

```bash
git clone https://github.com/seu-usuario/calculo-lucro-empresa.git
cd calculo-lucro-empresa
python calculoempresa.py
```

Requisito: Python 3.10 ou superior.

## Melhorias futuras

- Receber os valores de faturamento e custo via `input()`, tornando o cálculo dinâmico
- Tratar entradas inválidas (ex: custo maior que faturamento)
- Adicionar testes automatizados

## Autor

Gustavo de Lima Maximo — estudante de Análise e Desenvolvimento de Sistemas (Unisa)

