'''Escreva um programa que leia 30 valores inteiros positivos e
armazene-os em uma lista, e calcule e imprima:
• O menor valor da lista;
• A quantidade de elementos da lista que são divisíveis pelo
menor valor.'''

lista = []
while len(lista) < 30:
    try:
        num = int(input('Insira um número inteiro positivo:'))
        lista.append(num)
    except ValueError:
        print('Insira somente números')
menor = lista[0]
divisiveis = []
for i in range(30):
    if menor >= lista[i]:
        menor = lista[i]
for i in range(30):
    if lista[i] / menor:
        divisiveis.append(lista[i])

print(f'Menor Valor da lista {menor}')
print(f'Valores divisiveis pelo menor número', divisiveis)
    