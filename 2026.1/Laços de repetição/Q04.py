'''Peça um número e mostre a tabuada dele de 1 a 10.'''
n = int(input("Insira um número inteiro positivo:"))

for i in range(1,11):
    print(f"{i} x {n} = {i * n}")