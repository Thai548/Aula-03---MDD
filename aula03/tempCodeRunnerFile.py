array_venda_moveis = np.array(df_planilha_moveis['Custo Total (R$)'])

q1 = np.quantile(array_venda_moveis, 0.25) # 25%
q2 = np.quantile(array_venda_moveis, 0.50) #50%
q3 = np.quantile (array_venda_moveis, 0.75) # 75%

print('\nMedidas de Tendência Central')
print(30*"=")
print (f'Q1: {q1}')
print (f'Q2: {q2}')
print (f'Q3: {q3}')