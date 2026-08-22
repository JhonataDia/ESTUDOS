x = int(input("Insira o valor de x:"))

funcao = 0
if x <= 1:
    funcao = 1
    print(f"F(x) = {funcao}")
elif 1 < x <= 2:
    funcao = 2
    print(f"F(x) = {funcao}")
elif 2 < x <= 3:
    funcao = x**2
    print(f"F(X) = {funcao}")
elif x > 3:
    funcao = x**3
    print(f"F(x) = {funcao}")