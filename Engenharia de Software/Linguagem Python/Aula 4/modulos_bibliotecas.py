import matplotlib.pyplot as plt # Importa a biblioteca matplotlib para criação de gráficos

# Dados de exemplo
meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun']
vendas = [1500, 1800, 1200, 2200, 1700, 2500]

# Criação do gráfico de barras
plt.bar(meses, vendas, color='black')

# Adiciona rótulos aos eixos
plt.xlabel('Meses')
plt.ylabel('Vendas (R$)')

# Adiciona título ao gráfico
plt.title('Vendas Mensais')
 
# Exibe o gráfico
plt.show()
