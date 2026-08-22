import random

acertou = False
tentativa = 0
num_sorteado = random.randint(1,20)

while (not acertou or tentativa < 10):
    num_chute = int(input("Digite um número entre 1 e 20 na tentativa "
    "de adivinhar o número sorteado"))
    tentativa += 1
    if (num_chute = num_sorteado):
        print("Você acertou o número sorteado:", num_sorteado)
    
    acertou = True

print(f"Você tentou {tentativa} vezes")
