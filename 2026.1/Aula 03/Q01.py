"""Escreva um programa que leia o peso e a
altura de uma pessoa. Em seguida o programa
deve calcular e imprimir índice de massa
corpórea (IMC) dessa pessoa. Dado: IMC = PESO / ALTURA^2"""

peso = float(input("Insira seu peso em kg:"))
altura = float(input("Insira sua altura:"))
Imc = peso / altura**2

print(f"Seu imc é:{Imc:.2f}")