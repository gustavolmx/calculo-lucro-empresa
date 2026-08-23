## Calculando o lucro de uma empresa
faturamento_da_empresa = 1000 # tipo int = numero inteiro
custo_da_empresa = 400.45 # tipo float = numero com casas decimais
lucro = faturamento_da_empresa - custo_da_empresa
margem_de_lucro = lucro / faturamento_da_empresa
tempo_de_contrato = 200
tempo_anos = 200 / 12
tempo_meses = 170 % 12
teve_lucro = True # variavel tipo booleano = verdadeiro ou falso
#Mod = resto da divisao


print(f'faturamento foi de {faturamento_da_empresa}')
print(f'o custo foi de  {custo_da_empresa}')
print(f'o lucro foi de {lucro}')
print('a margem de lucro foi de', round(margem_de_lucro, 3)) #variavel round = arredonda os numeros nas operacoes feitas
print('tempo em anos e', int(tempo_anos)) #usando int em variaveis que nao vao dar numero interiro, com ela podemos sim
print('tempo em meses e', tempo_meses)
print(f'teve lucro {teve_lucro}')
