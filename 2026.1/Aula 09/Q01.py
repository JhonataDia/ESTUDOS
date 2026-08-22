'''Revise a função fatorial feita em aula anterior e escreva um
programa que teste esta função usando as técnicas vistas nesta
aula. Se o programa falhar nos testes, corrija-o até que passe em
todos os testes.'''



def fatorial(n):
    global x
    print(x)
    x = 0
    print(x)
    fat = 1
    for i in range(2, n+1):

        fat = fat * i
    return fat
assert fatorial(1) == 1
assert fatorial(5) == 120
assert fatorial(6) == 720
print('todos os testes passaram')
#Programa Principal
x = int(input('Número: '))
print('Fatorial: %d' % fatorial(x))
print(x)