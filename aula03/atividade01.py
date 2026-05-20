import pandas as pd
import numpy as np
import os

os.system('cls')

df_planilha_moveis = pd.read_csv('planilha_moveis.csv')

print('\nDados Obtido')
print(100 * '-')
print(df_planilha_moveis.head())


df_planilha_moveis['Custo Total (R$)'] = (
    df_planilha_moveis['Vendidos'] *
    df_planilha_moveis['Preco'] 
)


print()

print(df_planilha_moveis.head())
print()
print(df_planilha_moveis[['Produto', 'Custo Total (R$)']].head(10))



array_venda_moveis = np.array(df_planilha_moveis['Custo Total (R$)'])


media = np.mean(array_venda_moveis)
print(f'Média dos Custos: {media:.2f}')

mediana = np.median (array_venda_moveis)
print(f'\Mediana dos custos: {mediana:.2f}')

q1 = np.quantile(array_venda_moveis, 0.25) # 25%
q2 = np.quantile(array_venda_moveis, 0.50) #50%
q3 = np.quantile (array_venda_moveis, 0.75) # 75%

print('\nFaixa de Valores')
print(30*"=")
print (f'Faixa dos menores valores até Q1: {q1}')
print (f'Valor central de Vendas: {q2}')
print (f'Maior representatividade financeira: {q3}')
