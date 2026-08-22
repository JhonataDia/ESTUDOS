print("=== MENU === ")
print("[1] - CACHORRO QUENTE -- 100")
print("[2] - BAURO SIMPLES -- 101 ")
print("[3] - BAURU C/OVO -- 102")

codigo = int(input("Insira o código do item:"))
quantidade = int(input("Insira a quantidade de items:"))

if  codigo == 100:
    preco = 1.10
    valor_pagar = quantidade * preco
    print(f"O valor a ser pago é: {valor_pagar:.2f}")
elif codigo == 101:
    preco = 1.30
    valor_pagar = quantidade * preco
    print(f"O valor ser pago é {valor_pagar:.2f}")
elif codigo == 102:
    preco = 1.50
    valor_pagar = quantidade * preco
    print(f"O valor ser pago é {valor_pagar:.2f}")
else:
    print("Item inválido")