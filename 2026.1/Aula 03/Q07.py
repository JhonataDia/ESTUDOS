"""Pedro comprou um saco de ração com peso em
quilos. Pedro possui dois gatos para os quais
fornece a quantidade de ração em gramas.
Faça um programa que receba o peso do saco
de ração e a quantidade de ração fornecida
para cada gato. Calcule e mostre quanto restará
de ração no saco após cinco dias."""

peso_racao = float(input("Insira o peso da ração em kg:"))
consumo_diario = int(input("Informe o consumo diário de ração dos gatos em gramas:"))
resto = peso_racao * 1000 - ((consumo_diario * 2) * 5)

print(f"Após 5 dias restá no saco: {resto / 1000:.2f} Kg")