'''Peça vários números até o usuário digitar 0 e mostre a soma total'''

soma = 0
num = 1

while num !=0:
    num = float(input("Insira um número:"))
    soma += num
print(f"Soma = {soma}")