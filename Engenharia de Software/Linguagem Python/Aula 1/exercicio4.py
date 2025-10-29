# Conjuntos e Dicionários em Python
meu_conjunto = set()
print(meu_conjunto)

meu_conjunto.add(10)
meu_conjunto.add(20)
meu_conjunto.add(30)
print(meu_conjunto)

meu_conjunto.remove(20)
print(meu_conjunto)


dicionario1 = {}
dicionario1['nome'] = 'Ana'
dicionario1['idade'] = 25
dicionario1['cidade'] = 'São Paulo'
print(dicionario1)

dicionario2 = {'nome': 'Bruno', 'idade': 30, 'cidade': 'Rio de Janeiro'}
print(dicionario2)

dicionario3 = dict(nome='Carla', idade=28, cidade='Belo Horizonte')
print(dicionario3)

dicionario4 = dict([('nome', 'Daniel'), ('idade', 35), ('cidade', 'Curitiba')])
print(dicionario4)

import numpy as npy
my_array = npy.array([1, 2, 3, 4, 5])
print("Array Original:")
print(my_array)

quadrados = my_array ** 2
print("Array ao Quadrado:")
print(quadrados)

soma = npy.sum(my_array)
print("Soma dos Elementos do Array:")  
print(soma)

indice = my_array[2]
print("Elemento no Índice 2:")
print(indice)
