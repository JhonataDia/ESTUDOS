import random
import time
import os


def limpar_tela():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')


def escolher_tamanho():
    print("== ESCOLHA O TAMANHO DO MAPA == ")
    print("[1] - 10x10")
    print("[2] - 15x15")
    print("[3] - 20x20")

    try:
        opcao = int(input("Selecione o tamanho do mapa (1, 2 ou 3): "))
    except ValueError:
        opcao = 1

    if opcao == 1:
        return 10
    elif opcao == 2:
        return 15
    elif opcao == 3:
        return 20
    else:
        print("Opção inválida, selecionando 10x10")
        return 10


def criar_mapa(tamanho):
    matriz = []

    for i in range(tamanho):
        linha = []

        for j in range(tamanho):
            linha.append('⬜')

        matriz.append(linha)

    return matriz


def mostrar_instrucoes():

    print("🎮 CONTROLES")
    print("W = Cima")
    print("S = Baixo")
    print("A = Esquerda")
    print("D = Direita")

    print("\n📜 OBJETIVO")
    print("Pegue a 🗝️ chave e encontre a 🚪 saída.")
    print("Desvie dos 👾 inimigos e 🚧 obstáculos.")

    print("\n🧭 LEGENDA")
    print("🟥 = Jogador")
    print("🟦 = Caminho percorrido")
    print("🗝️ = Chave")
    print("🚪 = Saída")
    print("👾 = Inimigo")
    print("🚧 = Obstáculo")
    print("⬜ = Espaço vazio")
    print()


def mostrar_mapa(matriz):

    for linha in matriz:

        for item in linha:
            print(item, end=' ')

        print()


def iniciar_jogo(mapa, tamanho):

    jogador = '🟥'

    posicao = [0, 0]

    mapa[0][0] = jogador

    # ================= CHAVE =================

    cx = random.randint(0, tamanho - 1)
    cy = random.randint(0, tamanho - 1)

    while mapa[cx][cy] != '⬜':

        cx = random.randint(0, tamanho - 1)
        cy = random.randint(0, tamanho - 1)

    mapa[cx][cy] = '🗝️'

    chave = [cx, cy]

    # ================= SAÍDA =================

    x = random.randint(0, tamanho - 1)
    y = random.randint(0, tamanho - 1)

    while mapa[x][y] != '⬜':

        x = random.randint(0, tamanho - 1)
        y = random.randint(0, tamanho - 1)

    mapa[x][y] = '🚪'

    saida = [x, y]

    # ================= OBSTÁCULOS =================

    for _ in range(int(tamanho * 2)):

        ox = random.randint(0, tamanho - 1)
        oy = random.randint(0, tamanho - 1)

        if mapa[ox][oy] == '⬜':
            mapa[ox][oy] = '🚧'

    # ================= INIMIGOS =================

    inimigos = []

    quantidade_inimigos = tamanho // 3

    for _ in range(quantidade_inimigos):

        ix = random.randint(0, tamanho - 1)
        iy = random.randint(0, tamanho - 1)

        while mapa[ix][iy] != '⬜':

            ix = random.randint(0, tamanho - 1)
            iy = random.randint(0, tamanho - 1)

        mapa[ix][iy] = '👾'

        inimigos.append([ix, iy])

    return posicao, saida, inimigos, chave


def movimentar(posicao, mapa, tamanho, saida, chave, tem_chave):

    comando = input("Mover (W/A/S/D): ").lower()

    x, y = posicao

    novo_x, novo_y = x, y

    # ================= MOVIMENTAÇÃO =================

    if comando == 'w':
        novo_x -= 1

    elif comando == 's':
        novo_x += 1

    elif comando == 'a':
        novo_y -= 1

    elif comando == 'd':
        novo_y += 1

    # ================= VALIDAÇÃO =================

    if 0 <= novo_x < tamanho and 0 <= novo_y < tamanho:

        if mapa[novo_x][novo_y] == '🚧':

            print("\n🚧 Obstáculo encontrado!")

            time.sleep(1)

        else:

            # deixa rastro
            if [x, y] == saida:

                mapa[x][y] = '🚪'

            elif [x, y] == chave and tem_chave is False:

                mapa[x][y] = '🗝️'

            else:

                mapa[x][y] = '🟦'

            x, y = novo_x, novo_y

    else:

        print("\n❌ Movimento inválido!")

        time.sleep(1)

    posicao[0], posicao[1] = x, y

    # jogador aparece no mapa
    if mapa[x][y] != '🚪':
        mapa[x][y] = '🟥'

    return posicao


def mover_inimigo(inimigo, mapa, tamanho):

    movimentos = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    dx, dy = random.choice(movimentos)

    novo_x = inimigo[0] + dx
    novo_y = inimigo[1] + dy

    if 0 <= novo_x < tamanho and 0 <= novo_y < tamanho:

        if mapa[novo_x][novo_y] == '⬜' or mapa[novo_x][novo_y] == '🟦':

            mapa[inimigo[0]][inimigo[1]] = '🟦'

            inimigo[0] = novo_x
            inimigo[1] = novo_y

            mapa[novo_x][novo_y] = '👾'

    return inimigo


def rodar():

    tamanho = escolher_tamanho()

    mapa = criar_mapa(tamanho)

    jogador, saida, inimigos, chave = iniciar_jogo(mapa, tamanho)

    movimentos = tamanho * 4

    pontuacao = 0

    vida = 3

    inicio = time.time()

    tem_chave = False

    venceu = False

    perdeu = False

    while venceu is False and perdeu is False:

        tempo_atual = int(time.time() - inicio)

        limpar_tela()

        print(f"\n🎯 Pontuação: {pontuacao}")
        print(f"👣 Movimentos restantes: {movimentos}")
        print(f"❤️ Vida: {'❤️' * vida}")
        print(f"⏱️ Tempo: {tempo_atual}s\n")

        mostrar_instrucoes()

        mostrar_mapa(mapa)

        jogador = movimentar(
            jogador,
            mapa,
            tamanho,
            saida,
            chave,
            tem_chave
        )

        pontuacao += 10

        movimentos -= 1

        # ================= CHAVE =================

        if jogador == chave:

            tem_chave = True

            mapa[chave[0]][chave[1]] = '🟥'

            print("\n🗝️ Você encontrou a chave!")

            time.sleep(1)

        # ================= VITÓRIA =================

        if jogador == saida:

            if tem_chave:

                venceu = True

                limpar_tela()

                print("\n VOCÊ ENCONTROU A SAÍDA!")
                print(f" Pontuação final: {pontuacao}")
                print(f" Tempo total: {tempo_atual}s")

            else:

                print("\n🚪 A porta está trancada!")
                print("🗝️ Procure a chave!")

                time.sleep(1)

        # ================= TEMPO =================

        elif tempo_atual >= 120:

            perdeu = True

            print("\n⌛ Tempo esgotado!")

        # ================= MOVIMENTOS =================

        elif movimentos <= 0:

            perdeu = True

            print("\n💀 Você ficou sem movimentos!")

        else:

            # ================= INIMIGOS =================

            for inimigo in inimigos:

                mover_inimigo(inimigo, mapa, tamanho)

            # ================= COLISÃO =================

            for inimigo in inimigos:

                if jogador[0] == inimigo[0] and jogador[1] == inimigo[1]:

                    vida -= 1

                    print("\n👾 O inimigo te atacou!")
                    print(f"💔 Vida restante: {vida}")

                    time.sleep(1)

                    if vida <= 0:

                        perdeu = True

                        print("\n💀 GAME OVER!")


rodar()