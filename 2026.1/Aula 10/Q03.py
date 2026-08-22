'''Escreva um programa que leia 200 números inteiros e armazene-
os em um vetor V. Em seguida separe os elementos de V em dois

vetores A e B, de forma que o vetor A contenha os elementos dos
índices pares de V e B contenha os elementos dos índices ímpares
de V.'''

V = []
A = []
B = []

for i in range(10):
    try:
        num = int(input("Insira um número inteiro:"))
        V.append(num)
    except ValueError:
        print('Insira números inteiros')

for i in range(10):
    if i % 2 == 0:
        A.append(V[i])
    else:
        B.append(V[i])

print(f'Vetor A', A)
print(f'Vetor B', B)