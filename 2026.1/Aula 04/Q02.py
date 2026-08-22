'''Uma pessoa deseja alugar um imóvel, e a
imobiliária estabelece que o valor do aluguel
não pode ultrapassar 25% da renda mensal
do interessado.
Faça um programa que leia a renda mensal
e o valor do aluguel desejado, e informe se o
aluguel pode ou não ser aprovado.'''

renda = float(input("Insira sua renda mensal:"))
aluguel = float(input("Insira o valor do aluguel:"))

if aluguel > renda * 0.25:
    print("Aluguel não pode ser aprovado")

elif aluguel <= renda * 0.25:
    print("Aluguel Aprovado")
else:
    print("Erro..problema no sistema")