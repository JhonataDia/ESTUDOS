

n = int(input("Insira um número:"))

if n <= 0:
    print("Número inválido")

qtd_parcelas = 0
soma = 0
impar = 1

while soma < n:
    soma += impar
    impar += 2
    qtd_parcelas += 1

if soma == n:
    print(f"Quantidade perfeita, ganho de BA$ {qtd_parcelas}")
else:
    print("não é uma quantidade perfeita")
