"""Um grupo de amigos pretende alugar um carro
por um único dia. Consultadas duas agências,
a primeira cobra R$62,00 pela diária e R$1,40
por quilômetro rodado. A segunda cobra diária
de R$80,00 e mais R$1,20 por quilômetro
rodado. Escreva um programa que leia a
quantidade de quilômetros a serem rodados e
calcule e imprima na tela o preço a ser pago
em cada uma das agências."""

Km_rodados = int(input("Insira a quantidade de kms a serem rodados:"))
agencia_1 = 62 + Km_rodados * 1.40
agencia_2 = 80 + Km_rodados * 1.20

print(f"O preço na agência 1: R${agencia_1:.2f} e na agência 2: R${agencia_2:.2f}")
