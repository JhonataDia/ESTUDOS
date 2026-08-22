#Um funcionário recebe um salário fixo mais 4% de comissão
#sobre as vendas. Escreva um algoritmo que leia o valor do salário
#fixo de um funcionário e o valor de suas vendas, calcule e mostre
#na tela a comissão e o salário final do funcionário."

Sal_fixo = float(input("Insira seu salário:"))
vendas = float(input("Valor de suas vendas:"))
sal_final = Sal_fixo + (vendas*0.04)
print(f"Salário final: {sal_final:.2f}")