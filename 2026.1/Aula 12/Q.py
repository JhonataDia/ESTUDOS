dic_prob = {}

continuar = 's'
while continuar == 's' or continuar == 'S':
    particula = input('Insira o nome da particula:').strip()
    if particula in dic_prob:
        print('Essa particula já existe no dicionário')
    
    if particula not in dic_prob:
        try:
           probabilidade = float(input("Insira a probabilidade:"))
           dic_prob[particula] = probabilidade
        except ValueError:
            print('Digite um número válido')
    continuar = input("Deseja continuar?[s/n]:").strip().lower()
    if continuar !='s':
        print("Encerrando operação")
    

def menos_provavel(dic_prob):
    if not dic_prob:
        return None
    menor_valor = None
    for prob in dic_prob.values():
        if menor_valor is None or prob < menor_valor:
            menor_valor = prob
    
    resultado = []
    for particula, prob in dic_prob.items():
        if prob == menor_valor:
            resultado.append(particula)
    return resultado

saida = menos_provavel(dic_prob)
print(f'A(s) particula(s) menos provável(is) é(são){list(saida)}')



