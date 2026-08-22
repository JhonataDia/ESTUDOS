#DECLARAÇÃO DE NÃO PLÁGIO
#EU, JHONATA DIAS MIRANDA, MATRICULA: 25211301, declaro que esse código é foi feito totalmente por mim
#Sem o uso de qualquer ferramenta de inteligencia artificical ou códigos prontos

qtd_aluno = 0
qtd_serPro = 0
qtd_visitante = 0  #variáveis acumuladoras
total_arrecadado = 0
estoque_total = 0
total_clientes = 0
maior_troco = 0
total_vendas = 0
vendas_A = 0
vendas_SP = 0
vendas_V = 0

#função principal do programa, dependendo do tipo de consumidor o a constante preco muda
# essa constante será utilizada nos calculos presentes na funcao
#verifica se o valor pago é maior ou menos que o preco e roda os comandos dependendo da situação
#no final atualiza as variáveis acumuladoras que serão importantes para o nosso relatório
#atualiza o valor arrecadado também
def cadastro():
    global qtd_aluno, qtd_serPro, qtd_visitante, total_arrecadado, estoque_total, maior_troco
    global total_vendas, vendas_A, vendas_SP, vendas_V, total_clientes
    print("\n ======= RESTAURANTE UNIVERSITÁRIO =======")
    print("[1] - Aluno - R$1,50")
    print("[2] - Servidor/Professor - R$3,50")
    print("[3] - Visitante - R$12,00")
    
    if estoque_total <= 0:
        print("Sem estoque disponível")
        return
    escolha = int(input("Selecione o tipo de consumidor:"))
    if escolha == 1:
        preco = 1.50
        matricula = input("Insira sua mátricula(9 dígitos):")
        while len(matricula) != 9 or not matricula.isdigit():
            print("Mátricula Inválida, tente novamente")
            matricula = input("Insira novamente:")
    elif escolha == 2:
        preco = 3.50
    elif escolha == 3:
        preco = 12.00
    else:
        print("Opção inválida")
        return
    
    print(f"Valor da refeição:R${preco:.2f}")
    valor_pago = float(input("Insira o valor do pagamento:R$ "))

    while valor_pago < preco:
        print(f"Valor insuficiente, pague mais R${preco - valor_pago}")
        adicional = float(input("insira o Valor restante:R$ "))
        valor_pago += adicional
    
    if valor_pago >= preco:
        troco = valor_pago - preco
        if troco > maior_troco:
            maior_troco = troco
        print(f"Pagamento efetuado, seu troco foi de: R${troco:.2f}")
    if escolha == 1:
        qtd_aluno += 1
        total_clientes += 1
        total_vendas += 1
        vendas_A += 1.50
        estoque_total -= 1
    elif escolha == 2:
        qtd_serPro += 1
        total_clientes += 1
        total_vendas += 1
        vendas_SP += 3.50
        estoque_total -= 1
    elif escolha == 3:
        qtd_visitante += 1
        total_clientes += 1
        total_vendas += 1
        vendas_V += 12.00
        estoque_total -= 1
    
    total_arrecadado += preco
#função para encerrar / gerar o relário do dia
#ela pede o comando que somente o administrador conhece
#sem isso, o programa não permite o encerramento e a impressão do relatório
def finalizar_dia():
    global vendas_A, vendas_SP, vendas_V, total_clientes
    global total_arrecadado, qtd_aluno, qtd_serPro, qtd_visitante
    #percentual por categoria
    if total_clientes > 0:
        perc_aluno = (qtd_aluno / total_clientes) * 100
        perc_SP = (qtd_serPro / total_clientes) * 100
        perc_Vis = (qtd_visitante / total_clientes ) * 100
    else:
        perc_aluno = 0
        perc_SP = 0
        perc_Vis = 0
    #maior valor de vendas
    if vendas_A > vendas_SP and vendas_A > vendas_V:
        categoria = "Alunos"
        maior_valor = vendas_A
    elif vendas_SP > vendas_A and vendas_SP > vendas_V:
        categoria = "Servidor/Professor"
        maior_valor = vendas_SP
    elif vendas_V > vendas_A and vendas_V > vendas_SP:
        categoria = "Visitante"
        maior_valor = vendas_V
    #valor médio gasto por cliente
    if total_clientes > 0:
        Valor_medio = total_arrecadado / total_clientes
    else:
        Valor_medio = 0
        
    print("Use o comando 5555 para encerrar o programa")
    encerrar = int(input("Insira o comando para encerrar o programa:"))  
    if encerrar == 5555:
        print("\n==== QUANTIDADE DE REFEIÇÕES VENDIDAS ====")
        print(f"ALUNOS: {qtd_aluno} refeições")
        print(f"SERVIDORES/PROFESSORES: {qtd_serPro} refeições")
        print(f"VISITANTES: {qtd_visitante} refeições")
        print("\n=== TOTAL ARRECADADO ===")
        print(f" R${total_arrecadado:.2f}")
        print("\n=== PORCENTAGEM DE VENDAS ===")
        print(f"Alunos: {perc_aluno}%")
        print(f"Servidores/Professores: {perc_SP}%")
        print(f"Visitantes: {perc_Vis}%")
        print("\n=== MAIOR VALOR DE VENDAS ===")
        print(f"O maior valor de vendas foi da categoria {categoria} no valor de R${maior_valor}")
        print(f"GASTO MÉDIO POR CLIENTE: {Valor_medio:.2f}")
        print(f"Maior troco: {maior_troco:.2f}")
        print("\n Programa encerrado....")
def estoque():
    global estoque_total
    estoque = int(input("Insira a quantidade de refeições disponíveis:"))
    estoque_total += estoque

#programa principal
opcao = 0
while opcao != 2:
    print("=== MENU PRINCIPAL ===")
    print("[1] - Selecionar tipo de consumidor ")
    print("[2] - encerrar o programa e gerar o relatório diário")
    print("[3] - Controle de estoque")
    opcao = int(input("Selecione a opção desejada:"))
    if opcao == 1:
        cadastro()
    elif opcao == 2:
        finalizar_dia()
    elif opcao == 3:
        estoque()
    else:
        print("Opção inválida")
        
    
    


    
    
