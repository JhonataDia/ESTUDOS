'''Peça 5 números e mostre a soma deles.'''

soma = 0
for i in range(5):
    num = float(input("Insira um número:"))
    soma += num

print(f"Soma dos 5 números = {soma}")