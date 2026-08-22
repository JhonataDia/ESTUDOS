'''Escreva um programa que leia um número inteiro e uma
matriz 4 x 4 de inteiros, e obtenha uma segunda matriz
resultado do produto da matriz original pelo número lido.
Imprima a matriz resultado.'''
matriz = []
matriz_resultante = []
n = int(input('Digite um número inteiro:'))
for i in range(4):
    linha = []
    for j in range(4):
        print(f'Digite o elemento da posição ([{i}][{j}])')
        elemento = int(input(":"))
        linha.append(elemento)
    matriz.append(linha)
for i in range(4):
    linha_multiplicado = []
    for j in range(4):
        multiplicado = n * matriz[i][j]
        linha_multiplicado.append(multiplicado)
    matriz_resultante.append(linha_multiplicado)
print('\n Matriz resultante')
for i in range(4):
    for j in range(4):
        print(f'{matriz_resultante[i][j]}', end= '\t')
    print()
