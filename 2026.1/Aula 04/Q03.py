'''Uma empresa de tecnologia está selecionando
candidatos para uma vaga de programador e exige
os seguintes requisitos:
• Ter idade igual ou superior a 21 anos;
• Possuir curso superior completo;
• Ter pelo menos 2 anos de experiência na área.
Escreva um programa que leia a idade, se o
candidato possui curso superior (sim ou não) e o
tempo de experiência (em anos), e informe se o
candidato está apto ou não para a vaga.'''

idade = int(input("Insira sua idade:"))
superior = input("Possui curso superiror [S]/[N]:")
exp = int(input("Experiência em anos:"))

if (idade >= 21) and (superior == 'S' or superior == 's') and (exp >= 2):
    print("Você está apto a vaga")
else:
    print("Você não está apto a vaga")