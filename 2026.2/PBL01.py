total_arrecado = 0

rodando = True
while rodando:
    print('\n=== BEM VINDO AO CUCA ===')
    print('[1] - VENDER INGRESSO')
    print('[2] - CALCULAR PREMIAÇÃO')
    print('[3] - SAIR DO PROGRAMA')
    try:
        opcao = int(input('\n SELECIONE UMA OPÇÃO:'))
        if opcao == 1:
            try:
                    
                lotacao = int(input('\n LOTAÇÃO MÁXIMA:'))
            except ValueError:
                print('Lotação inválida, digite um número inteiro')
                continue
                for i in range(1, lotacao+1):
                    print(f"lotação {i}/{lotacao}")
                    try:
                        idade = int(input("\nInsira a idade:"))
                    except ValueError:
                        print('Idade inválida, insira um número inteiro positivo')
                        continue

                        if idade <= 9:
                            print('Crianças até 9 anos não pagam')
                            preco = 0.0
                            total_arrecado += preco
                        elif 10 <= idade <= 17:
                            print('Pessoas entre 10 e 17 anos pagam 15.00')
                            preco = 15.00
                        else:
                            print("Pessoas acima de 18 anos pagam R$40.00(Alunos da UEFS pagam R$20.00)")
                            aluno = input('Você é aluno da UEFS?[S/N]:').strip().upper()
                            if aluno == 'S':
                                verificar = True
                                while verificar:
                                        matricula = int(input("Digite sua matricula(9 digitos):")).strip()

                                        if len(matricula) == 9:
                                            print('Matricula Válida')
                                            verificar = False
                                        else:
                                            print('Mátricula inválida, ela deve conter 9 digitos e ser composta apenas por números')
                                            verificar = True
                                preco = 20.00
                            else:
                                preco = 40.00
                            if preco == 0.0:
                                print('Ingresso Gratuito emitido')
                            else:
                                pago_com_sucesso = False
                                restante = preco

                                while not pago_com_sucesso:
                                    try:
                                        valor_pago = float(input(f'Valor À ser pago:R${restante:.2f}:R$ '))
                                        if valor_pago >= restante:
                                            troco = valor_pago - restante
                                            if troco > 0:
                                                print(f'Troco de R${troco:.2f}')
                                            print('Pagamento concluido com sucesso')
                                            total_arrecado += preco
                                            pago_com_sucesso = True
                                        else:
                                            restante -= valor_pago
                                            print(f'valor insuficiente! faltam R$`{restante:.2f}')
                                    except ValueError:
                                        print('Por favor digite um valor número válido')
                
                    






