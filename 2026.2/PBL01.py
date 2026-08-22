total_arrecado = 0

rodando = True
while rodando:
    print('\n=== BEM VINDO AO CUCA ===')
    print('[1] - VENDER INGRESSO')
    print('[2] - SAIR DO PROGRAMA')
    try:
        lotacao = int(input('\n LOTAÇÃO MÁXIMA:'))
        opcao = int(input('\n SELECIONE UMA OPÇÃO:'))
        if opcao == 1:

            for i in range(lotacao):
                try:
                    idade = int(input("\nInsira a idade:"))

                    if idade <= 9:
                        print('Crianças até 9 anos não pagam')
                        preco = 0.0
                        total_arrecado += preco
                    elif 10 <= idade <= 17:
                        print('Pessoas entre 10 e 17 anos pagam 15.00')
                        preco = 15.00
                    elif idade >= 18:
                        print("Pessoas acima de 18 anos pagam 40.00, Alunos da UEFS pagam 20.00")
                        try:
                            aluno = input('Você é um aluno da UEFS?[S/N]:').upper()
                            if aluno == 'S':
                                try:
                                    matricula = int(input(""))
                            try:
                                valor_pago = float(input('Valor pago:'))

                                if valor_pago >= preco:
                                    troco = valor_pago - preco
                                    print(f'Troco de: R${troco:.2f}')
                                    total_arrecado += preco

                                elif valor_pago < preco:
                                    restante = preco - valor_pago



