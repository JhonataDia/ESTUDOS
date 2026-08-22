'''Escreva um programa que leia 30 números inteiros e armazene-os
em uma lista A e leia também um inteiro n. Em seguida seu
programa deve procurar o valor n em A e imprimir a posição em
que este aparece. Se o elemento não estiver no vetor, o programa
deve imprimir uma mensagem indicando que o elemento não
pertence ao vetor.'''
vetor = []
for i in range(30):
    try:
        num = int(input('Insira um número inteiro:'))
        vetor.append(num)
    except ValueError:
        print('Insira somente números inteiros')

n = int(input("Digite um número inteiro(n):"))
encontrou = False
for i in range(30):
    if n == vetor [i]:
        print(f'O número {n} aparece na posição Vetor[{i}]')
        encontrou = True

if encontrou == False:
    print(f'O número {n} não pertence ao vetor')