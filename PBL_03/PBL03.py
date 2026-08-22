'''Eu jhonata Dias Miranda, Aluno Mi-Algoritimos 26.1, matricula 25211301
declaro que este código foi feito inteiramente por mim sem auxilio de IA ou códigos prontos 
'''


import os #Biblioteca utilizada para verificar a existência de arquivos.
 
 #classe jogador com todas as informações que precisa conter no objeto
class Jogador:
    def __init__(self, id, nome):    
        self.id = id
        self.nome = nome
        self.vitorias = 0
        self.derrotas = 0
        self.empates = 0
        self.pontos = 0

class Partida:       
    def __init__(self, id, jogador1, jogador2, resultado):
        self.id = id
        self.jogador1 = jogador1    # Classe que representa uma partida disputada entre dois jogadores
        self.jogador2 = jogador2    # Armazena os participantes e o resultado do confronto
        self.resultado = resultado

# Gera um identificador único para novos registros
# O ID é calculado com base na quantidade de linhas do arquivo
def gerar_id(arquivo):

    if not os.path.exists(arquivo):
        return 1
    with open(arquivo,"r", encoding="utf-8") as arq:
        linhas = arq.readlines()
    return len(linhas) + 1

# Realiza o cadastro de um novo jogador
# Solicita o nome, gera um ID e salva os dados no arquivo jogadores.txt
def cadastrar_jogador():

    nome = input("Digite o nome do jogador: ")
    id = gerar_id("jogadores.txt")
    jogador = Jogador(id, nome)
    with open("jogadores.txt", "a", encoding="utf-8") as arq:
        arq.write(
            f"{jogador.id};"
            f"{jogador.nome};"
            f"{jogador.vitorias};"
            f"{jogador.derrotas};"
            f"{jogador.empates};"
            f"{jogador.pontos}\n"
        )

    print("\n===== JOGADOR CADASTRADO =====")
    print(f"ID: {jogador.id}")
    print(f"Nome: {jogador.nome}")
# Procura um jogador pelo ID informado
# Retorna os dados do jogador caso seja encontrado
def buscar_jogadores(id_procurado):
    try:
        with open("jogadores.txt", "r", encoding="utf-8") as arq:
            for linha in arq:
                dados = linha.strip().split(";")
                if int(dados[0]) == id_procurado:
                   return dados
    except FileNotFoundError:
        return None
    return None
# Atualiza as estatísticas dos jogadores após o registro de uma partida
# Modifica vitórias, derrotas, empates e pontuação
def atualizar_jogadores(id1, id2, resultado):
    jogadores = []

    with open("jogadores.txt", "r", encoding="utf-8") as arq:
        for linha in arq:
            jogadores.append(linha.strip().split(";"))

    for jogador in jogadores:
        if int(jogador[0]) == id1:                     

            if resultado == 1:
                jogador[2] = str(int(jogador[2]) + 1)
                jogador[5] = str(int(jogador[5]) + 3)

            elif resultado == 3:
                jogador[4] = str(int(jogador[4]) + 1)
                jogador[5] = str(int(jogador[5]) + 1)

            elif resultado == 2:
                jogador[3] = str(int(jogador[3]) + 1)

        elif int(jogador[0]) == id2:

            if resultado == 2:
                jogador[2] = str(int(jogador[2]) + 1)
                jogador[5] = str(int(jogador[5]) + 3)

            elif resultado == 3:
                jogador[4] = str(int(jogador[4]) + 1)
                jogador[5] = str(int(jogador[5]) + 1)

            elif resultado == 1:
                jogador[3] = str(int(jogador[3]) + 1)

    with open("jogadores.txt", "w", encoding="utf-8") as arq:
        for jogador in jogadores:
            arq.write(";".join(jogador) + "\n")


def registrar_partidas():
    try:
        id1 = int(input('ID do jogador 1:'))
        id2 = int(input('ID do jogador 2:'))
    except ValueError:
        print("Digite apenas números")
        return
    jogador1 = buscar_jogadores(id1)
    jogador2 = buscar_jogadores(id2)
    if jogador1 == None or jogador2 == None:
        print("Um dos jogadores não existe")
        return
    elif id1 == id2:
        print('Um jogador não pode jogar contra ele mesmo')
        return
    print('[1] - jogador 1 venceu')
    print('[2] - jogador 2 venceu')
    print('[3] - empate')
    try:
        resultado = int(input("resultado:"))
        id_partida = gerar_id("partidas.txt")
        if 1 <= resultado <= 3:
            partida = Partida(
                id_partida,
                id1,
                id2,
                resultado
            )
            with open("partidas.txt", "a", encoding="utf-8") as arq:
               
                arq.write(
                   f"{partida.id};"
                   f"{partida.jogador1};"
                   f"{partida.jogador2};"
                   f"{partida.resultado}\n"
                )
            print("Partida Registrada")
            atualizar_jogadores(id1, id2, resultado)
        else:
            print("Opção inválida")
    except ValueError:
        print('Insira só números inteiros')
def consultar_jogador():
    try:
        id_procurado = int(input("Digite o ID do jogador: "))
        jogador = buscar_jogadores(id_procurado)
        if jogador == None:
            print("Jogador não encontrado!")
            return
    except ValueError:
        print('Digite apenas números')
        return
    print("\n===== DADOS DO JOGADOR =====")
    print("ID:", jogador[0])
    print("Nome:", jogador[1])
    print("Vitórias:", jogador[2])
    print("Derrotas:", jogador[3])
    print("Empates:", jogador[4])
    print("Pontos:", jogador[5])

    print("\n===== HISTÓRICO =====")
    try:
        with open("partidas.txt", "r", encoding="utf-8") as arq:
            encontrou = False

            for linha in arq:
                dados = linha.strip().split(";")

                id_partida = dados[0]
                jogador1 = int(dados[1])
                jogador2 = int(dados[2])
                resultado = int(dados[3])

                if jogador1 == id_procurado or jogador2 == id_procurado:

                    encontrou = True

                    print("\nPartida:", id_partida)

                    if resultado == 3:
                        print("Resultado: Empate")

                    elif resultado == 1:

                        if jogador1 == id_procurado:
                            print("Resultado: Vitória")
                        else:
                            print("Resultado: Derrota")

                    elif resultado == 2:

                        if jogador2 == id_procurado:
                            print("Resultado: Vitória")
                        else:
                            print("Resultado: Derrota")

            if not encontrou:
                print("Nenhuma partida encontrada.")

    except FileNotFoundError:
        print("Nenhuma partida registrada.")
def ranking():
    jogadores = []
    try:
        with open("jogadores.txt", "r", encoding="utf-8") as arq:
            for linha in arq:
                dados = linha.strip().split(";")
                jogadores.append(dados)
    except FileNotFoundError:
        print("Nenhum jogador cadastrado.")
        return
    for i in range(len(jogadores)):
        maior = i
        for j in range(i + 1, len(jogadores)):
            if int(jogadores[j][5]) > int(jogadores[maior][5]):
                 maior = j
            elif int(jogadores[j][5]) == int(jogadores[maior][5]):
                if int(jogadores[j][2]) > int(jogadores[maior][2]):
                    maior = j
                elif int(jogadores[j][2]) == int(jogadores[maior][2]):
                    if int(jogadores[j][4]) > int(jogadores[maior][4]):
                        maior = j
                    elif int(jogadores[j][4]) == int(jogadores[maior][4]):
                        if int(jogadores[j][3]) < int(jogadores[maior][3]):
                            maior = j

        jogadores[i], jogadores[maior] = jogadores[maior], jogadores[i]
    print("\n===== RANKING =====")

    for i in range(len(jogadores)):
        print(
             f"{i+1}º - {jogadores[i][1]} | "
             f"Pontos: {jogadores[i][5]} | "
             f"Vitórias: {jogadores[i][2]}"
           )
def maior_sequencia_vitorias():
    jogadores = []
    with open("jogadores.txt", "r", encoding="utf-8") as arq:
        for linha in arq:
            jogadores.append(linha.strip().split(";"))

    melhor_jogador = ""
    maior_sequencia = 0

    for jogador in jogadores:
        id_jogador = int(jogador[0])
        sequencia_atual = 0
        melhor_do_jogador = 0
        try:
            with open("partidas.txt", "r", encoding="utf-8") as arq_partidas:
                for linha in arq_partidas:
                    dados = linha.strip().split(";")

                    jogador1 = int(dados[1])
                    jogador2 = int(dados[2])
                    resultado = int(dados[3])

                    participou = (
                        jogador1 == id_jogador or
                        jogador2 == id_jogador
                    )
                    if participou:
                        venceu = (
                            (resultado == 1 and jogador1 == id_jogador)
                            or
                            (resultado == 2 and jogador2 == id_jogador)
                        )
                        if venceu:
                            sequencia_atual += 1
                            if sequencia_atual > melhor_do_jogador:
                                melhor_do_jogador = sequencia_atual
                        else:
                            sequencia_atual = 0
        except FileNotFoundError:
            return None, 0

        if melhor_do_jogador > maior_sequencia:
            maior_sequencia = melhor_do_jogador
            melhor_jogador = jogador[1]

    return melhor_jogador, maior_sequencia
def gerar_relatorio():
    jogadores = []
    try:
        with open("jogadores.txt", "r", encoding="utf-8") as arq:
            for linha in arq:
                jogadores.append(linha.strip().split(";"))
    except FileNotFoundError:
        print("Nenhum jogador cadastrado")
        return
    total_jogadores = len(jogadores)
    if len(jogadores) == 0:
        print("Nenhum jogador cadastrado.")
        return

    try:
        with open("partidas.txt", "r", encoding="utf-8") as arq:
            total_partidas = len(arq.readlines())
    except FileNotFoundError:
        total_partidas = 0
    #encontrar o lider do ranking
    lider = jogadores[0]

    for jogador in jogadores:
        if int(jogador[5]) > int(lider[5]):
            lider = jogador
    #jogador com mais derrotas
    mais_derrotas = jogadores[0]
    for jogador in jogadores:
        if int(jogador[3]) > int(mais_derrotas[3]):
            mais_derrotas = jogador
    
    nome_seq, seq = maior_sequencia_vitorias() #chamada da função para encontrar jogador com a maior sequencia de vitorias
    #gerar arquivo
    with open("relatorio.txt", "w", encoding="utf-8") as arq:

        arq.write("===== RELATÓRIO =====\n\n")

        arq.write(f"Total de jogadores: {total_jogadores}\n")
        arq.write(f"Total de partidas: {total_partidas}\n\n")

        arq.write(
            f"Líder: {lider[1]} "
            f"({lider[5]} pontos)\n"
        )

        arq.write(
            f"Mais derrotas: {mais_derrotas[1]} "
            f"({mais_derrotas[3]} derrotas)\n\n"
        )
        if nome_seq == "":
           arq.write(
               "Maior sequência de vitórias: Nenhuma partida registrada\n\n"
            )
        else:
            arq.write(
                f"Maior sequência de vitórias: "
                f"{nome_seq} ({seq} vitórias consecutivas)\n\n"
            )

        arq.write("===== RANKING =====\n")
        for i in range(len(jogadores)):
            arq.write(
               f"{i+1}º - {jogadores[i][1]} | "
               f"Pontos: {jogadores[i][5]}\n"
            )

    print("Relatório gerado com sucesso!")
#Menu principal
continuar = True
while continuar == True:
    print('[1] - Cadastrar jogadores')
    print('[2] - Registrar Partida')
    print('[3] - Consultar Jogador')
    print('[4] - exibir ranking')
    print('[5] - Gerar Relatório')
    print('[6] - Sair')
    try:
        opcao = int(input("Selecione uma opção:"))
        if opcao == 1:
            cadastrar_jogador()
        elif opcao == 2:
            registrar_partidas()
        elif opcao == 3:
            consultar_jogador()
        elif opcao == 4:
            ranking()
        elif opcao == 5:
            gerar_relatorio()
        elif opcao == 6:
            print('Encerrando programa')
            continuar = False
        else:
            print('Opção inválida')
    except ValueError:
        print('Insira somente números inteiros')