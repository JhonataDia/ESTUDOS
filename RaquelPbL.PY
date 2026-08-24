pessoas_pagantes=0
ingresso_1=0
ingresso_2=15.00
ingresso_3=40.00
ingresso_4=20.00
valor_arrecadado2=0
valor_arrecadado3=0
valor_arrecadado3=0
valor_arrecadado4=0
pessoas_total=0
codigo_encerramento = "4thmjw94"
valor_total_arrecadado=0

rodar= True
while rodar:
    print("===== MENU INICIAL =====")
    print("EVENTO GAME-CON BAHIA POCKET!")
    print("Seja bem-vindo, desenvolvemos esse programa para\nfacilitar a logística do evento.")
    
    lotaçao_max= int(input("\nDigite a quantidade máxima de pessoas que o evento suportará hoje: "))
    for i in range(lotaçao_max):

      #SISTEMA DE VENDA DE INGRESSOS
        opcao= int(input("------------\n(1) - VENDA DE INGRESSOS\n(2) - VOLTAR AO INÍCIO\n(3) - ENCERRAR SISTEMA\nEscolha uma opção: "))
    
        if opcao==1:
         print(f"\n*Faltam {lotaçao_max} pessoas para atingir a lotação máxima*")

        if opcao == 1:
            print("------------\nQual categoria de ingressos o cliente deseja comprar?")
            print(" (1) - INGRESSO PARA CRIANÇAS (até 9 anos)")
            print(" (2) - INGRESSO PARA ADOLESCENTES (10 até 17 anos)")
            print(" (3) - INGRESSO PARA ADULTOS (a partir de 18 anos)")
            print(" (4) - INGRESSO PARA ESTUDANTES DA UEFS (a partir de 18 anos)")
            opcao_1= int(input(" Digite a opção escolhida: "))

              #até 9 anos
            if opcao_1==1:
               lotaçao_max-= 1
               print("\nINGRESSO ESCOLHIDO TIPO 1")
               print("Valor a ser pago: 0.00")
               pessoas_total+=1

              #10 até 17 anos
            elif opcao_1==2:
               lotaçao_max-=1
               pessoas_pagantes+=1
               print("\nINGRESSO ESCOLHIDO TIPO 2")
               print("Valor a ser pago: R$15.00")
               valor_pago= float(input("\n>>Com quantos reais o cliente deseja pagar?: "))
               troco= valor_pago-ingresso_2
               if valor_pago<ingresso_2:
                  print("VALOR INSUFICIENTE PARA COMPRA")
               else:
                print(f"\n>>>Devolva de troco R${troco}")
                valor_arrecadado2+=15
                pessoas_total+=1
                  

              #18 anos
            elif opcao_1==3:
               lotaçao_max-=1
               pessoas_pagantes+=1
               print("\nINGRESSO ESCOLHIDO TIPO 3")
               print("Valor a ser pago: R$40.00")
               valor_pago= float(input("\n>>Com quantos reais o cliente deseja pagar?: "))
               troco= valor_pago-ingresso_3
               if valor_pago<ingresso_3:
                 print("VALOR INSUFICIENTE PARA COMPRA")
               else:
                 print(f"\n>>>Devolva de troco R${troco}")
                 valor_arrecadado3+=40
                 pessoas_total+=1

              #estudantes uefs
            else:
               print("\nINGRESSO ESCOLHIDO TIPO 4")
               print("Digite sua matrícula para efetuar compra:")
               matricula= input("")
               if len(matricula) == 9 and matricula.isdigit():
                print("\nMatrícula válida!")
                lotaçao_max-=1
                pessoas_pagantes+=1
                print("Valor a ser pago: R$20.00")
                valor_pago= float(input(">>Com quantos reais o cliente deseja pagar?: "))
                troco= valor_pago-ingresso_4

                if valor_pago<ingresso_4:
                 print("VALOR INSUFICIENTE PARA COMPRA")
                else:
                 print(f"\n>>>Devolva de troco R${troco}")
                 valor_arrecadado4+=20
                 pessoas_total+=1

               else:
                  print("Matrícula inválida.")

        elif opcao==2:
           pessoas_pagantes=0
           valor_arrecadado2=0
           valor_arrecadado3=0
           valor_arrecadado3=0
           valor_arrecadado4=0
           pessoas_total=0
           valor_total_arrecadado=0
           print("=== REINICIANDO DIA DO EVENTO ===")
           lotaçao_max= int(input("\nDigite a quantidade máxima de pessoas que o evento suportará hoje: "))
           continue
           if pessoas_total==lotaçao_max or codigo_encerramento =="4thmjw94":
             rodar=False
             

        else:
          codigo_encerramento=input("Se deseja encerrar o sistema digite o código de encerramento: ")
          if codigo_encerramento == "4thmjw94":
            break
          else:
            print("\nCódigo inválido, vamos continuar a venda de ingressos.")
            rodar=True

    if pessoas_total==lotaçao_max or codigo_encerramento=="4thmjw94":
     rodar=False
     
     valor_total_arrecadado=valor_arrecadado2+valor_arrecadado4+valor_arrecadado3

    if valor_total_arrecadado<=300:
      premiação=valor_total_arrecadado*10/100

    elif 300.01<=valor_total_arrecadado<=700:
     premiação=valor_total_arrecadado*15/100
    else:
     premiação=valor_total_arrecadado*20/100

    print(f"Fim do dia de evento, o valor de R${premiação} será distribuído\nentre as três primeiras pessoas colocadas no pódio!")



     

