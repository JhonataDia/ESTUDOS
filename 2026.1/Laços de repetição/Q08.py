'''Conte quantos números pares o usuário digitou (até digitar 0).'''
qtd_par = 0
rodando = True
while rodando = True:
    num = float(input("Insira um número:"))
    if num == 0:
        rodando = False
    
    if num % 2 == 0:
        qtd_par += 1
     

    
print(f"Quantidade de números pares: {qtd_par}")
    
