"""Escreva um programa que calcule o valor do
desconto de uma mercadoria paga a vista e
o valor total a ser pago. O programa deve ler
o valor da mercadoria e a porcentagem do
desconto. Depois o programa deve calcular
e imprimir na tela o valor do desconto e o
novo valor da mercadoria com o desconto."""

valor_mercadoria = float(input("Insira o valor da mercadoria:"))
porcentagem_desconto = int(input("Insira a % de desconto:"))
desconto = valor_mercadoria * (porcentagem_desconto / 100)
novo_valor = valor_mercadoria - desconto

print(f"O valor do desconto foi de: R${desconto:.2f} e o novo valor da mercadoria é: R${novo_valor:.2f}")