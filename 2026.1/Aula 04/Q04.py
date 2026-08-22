'''Faça um programa que leia as seguintes
informações de uma pessoa, nesta ordem:
• Altura (em metros)
• Sexo (M ou F)
Como saída, determine o peso ideal, arredondado
com até duas casas decimais, dado por:
• Para homens: (72. 7 × altura) − 58
• Para mulheres: (62. 1 × altura) − 44. 7'''

Altura = float(input("Insira sua altura em m:"))
sexo = input("Informe seu sexo [M]/[F]:")

if sexo == 'M' or sexo == 'm':
    peso_ideal = 72.7 * Altura - 58
    print(f"Seu peso ideal é {peso_ideal:.2f}Kg")

elif sexo == 'F' or sexo == 'f':
    peso_ideal = 62.1 * Altura - 58
    print(f"Seu peso ideal é:{peso_ideal:.2f}Kg")

else:
    print("Sexo inválido")