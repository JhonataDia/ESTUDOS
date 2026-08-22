"""Cada degrau de uma escada tem X de altura.
Faça um programa que receba essa altura e a
altura que o usuário deseja alcançar subindo a
escada. Calcule e mostre quantos degraus o
usuário deverá subir para atingir o seu
objetivo, sem se preocupar com a altura do
usuário."""

altura_degrau = float(input("Insira a altura do degrau:"))
altura_desejada = float(input("Insira a altura que deseja alcançar:"))

qtd_degraus = altura_desejada // altura_degrau 
print(f"A quantidade de degraus que você deverá subir é {qtd_degraus}")