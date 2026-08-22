'''Ajude um nutricionista a calcular por
quantos dias um pacote de suplemento
alimentar irá durar. Escreva um programa
que leia o peso de uma pessoa (em kg) e o
peso total do pacote de suplemento (em kg),
e calcule e imprima a quantidade de dias
que o suplemento irá durar. A tabela ao lado
indica a quantidade diária recomendada de
consumo de acordo com a faixa de peso da
pessoa:'''

peso_pessoa = float(input("insira seu peso em Kg:"))
peso_suple = float(input("Insira o peso do suplemento em Kg:"))

if peso_pessoa <= 50:
    qtd_dias = (peso_suple * 1000) // 40
    print(f"Suplemento irá durá: {qtd_dias} dias")
elif 51 <= peso_pessoa <= 70:
    qtd_dias = (peso_suple * 1000) // 60
    print(f"Suplemento irá durá: {qtd_dias} dias")
elif 71 <= peso_pessoa < 90:
    qtd_dias = (peso_suple * 1000) // 80
    print(f"Suplemento irá durá: {qtd_dias} dias")
elif 91 < peso_pessoa < 110:
    qtd_dias = (peso_suple * 1000) // 100
    print(f"Suplemento irá durá: {qtd_dias} dias")
else:
    qtd_dias = (peso_suple * 1000) // 120
    print(f"Suplemento irá durá: {qtd_dias} dias")
