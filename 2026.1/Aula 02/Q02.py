"""Sabe-se que para iluminar de maneira correta os cômodos de uma
casa, para cada m2 deve-se usar 18 W de potência. Escreva um
algoritmo que leia as dimensões de um cômodo retangular (em
metros), calcule e mostre a sua área (em m2) e a potência de
iluminação que deverá ser utilizada."""

comprimento = float(input("Insira o comprimento do cômodo em m:"))
largura = float(input("Insira a largura do cômodo em m:"))
area = comprimento * largura 

print(f"A área do cômodo é: {area:.2f} m^2")
print(f"A potência de iluminação que deve ser usada é: {(area * 18):.2f}W")