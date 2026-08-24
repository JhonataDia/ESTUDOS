#funções
def compra(lotacao_pessoas):
    print('\n=== COMPRA DE INGRESSOS ===')
    print('Selecione o tipo de ingresso')
    print('[1] - Crianças até 9 anos')
    print('[2] - Pessoas de 10 até 17 anos')
    print('[3] - Pessoas Acima de 18 anos')
    print('[4] - Estudantes uefs')

    for i in range(1, lotacao_pessoas +1):

            try:

                ingresso = int(input('Tipo de ingresso:'))

                if ingresso == 1:
                    print('Ingresso Gratuito emitido')
                    preco



def lotacao():
    print('INDIQUE A QUANTIDADE MÁXIMA DE PESSOAS QUE O LOCAL COMPORTA:')
    try:
        lotacao_max = int(input('Lotação:'))
    except ValueError:
        print('Entrada inválida, insira somente números inteiros e positivos')
    return lotacao_max

def encerrar_dia():

def sair():






#programa principal 


rodando = True

while rodando:
    print('\n==== BEM VINDO AO CUCA ====')
    print('\nSISTEMA DE VENDAS DE INGRESSO')
    print('[1] - Comprar Ingresso')
    print('[2] - Encerrar o dia')
    print('[3] - Lotação do espaço')
    print('[4] - Sair do programa')
    try:
        lotacao_pessoas = lotacao()
        opcao = int(input('Selecione uma opção:'))
        
        if opcao == 1:
            compra(lotacao_pessoas)
        elif opcao == 2:
            encerrar_dia()
        
        elif opcao == 4:
            sair()
        else:
            print('Opção inválida, selecione uma das opções disponíveis')
    except ValueError:
        print('Entrada Inválida, insira somente números')
