'''Escreva um programa que leia uma matriz 10x10 e encontre
e imprima o maior e o menor elemento da matriz.'''
matriz = []
menor = matriz[0][0]
maior = matriz[0][0]
for i in range(10):
    linha = []
    for j in range(10):
        num = int(input(f'Digite um número:'))
        linha.append(num)
    matriz.append(linha)

for i in matriz:
    