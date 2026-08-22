'''Para participar de uma competição
esportiva, a pessoa deve ter entre 16 e 40
anos e possuir altura mínima de 1,60m.
Escreva um programa em Python que leia a
idade e a altura de uma pessoa e apresente
na tela uma mensagem informando se ela
está apta a participar da competição ou
não.'''

idade = int(input("Insira sua idade:"))
altura = float(input("Insira sua altura:"))

if 16 <= idade <= 40 and altura >= 1.60:
    print("Você está apto a participar")
else:
    print("Você não está apto a participar")