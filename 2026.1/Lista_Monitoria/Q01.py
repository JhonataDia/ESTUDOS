num = int(input("Insira um número inteiro:"))
if num < 0: 
    print("Número inválido")
else:
    i = 0
    while i * i < num:
        i += 1
    
    if i * i == num:
        print(f"{num} é um quadrado perfeito")
    else:
        print(f"{num} não é um quadrado perfeito")