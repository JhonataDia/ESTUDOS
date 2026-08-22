"""João recebeu seu salário e precisa pagar duas contas que estão
atrasadas. João deverá pagar de multa 2% do valor de cada conta.
Escreva um algoritmo que leia o valor do salário de João e o valor
de cada uma das contas, calcule e mostre na tela quanto restará do
salário de João."""

Sal_Joao = float(input("Insira seu salário:"))
conta_1 = float(input("Valor conta 1:"))
conta_2 = float(input("Valor conta 2:"))

sal_final = Sal_Joao -((conta_1 + conta_1 * 0.02) + (conta_2 + conta_2 * 0.02))
print(f"Salário restante: {sal_final:.2f}")