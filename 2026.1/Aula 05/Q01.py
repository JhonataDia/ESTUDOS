'''1 - Escrever um programa que leia um número inteiro n e calcule e mostre a tabuada do n. Mostre a
tabuada na forma:
1 x n = n
2 x n = 2n
3 x n = 3n
...
10 x n = 10n'''

n = int(input("Insira um número inteiro positivo:"))

for i in range(1,11):
    print(f"{i} x {n} = { i * n}")