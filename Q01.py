class Entrevistado:
    def __init__(self, nome, idade, sexo, numFilhos, salario):
        self.nome = nome
        self.idade = idade 
        self.sexo = sexo
        self.numFilhos = numFilhos
        self.salario = salario

entrevistados = {}
for i in range (12):
    print('Entrevistado:',i+1)
    nome = input('Nome completo:').upper()
    idade = int(input("Idade:"))
    sexo = input('Sexo[M/F]:').upper()
    numFilhos = int(input('Número de filhos:'))
    salario = float(input('Salário:'))
    entrevistados[i] = Entrevistado(nome, idade, sexo, numFilhos, salario)

def media_salarial(entrevistados):
    soma = 0
    for chave in entrevistados:
        soma += entrevistados[chave].salario
    media = soma / len(entrevistados)
    return media

def sexo_salario(entrevistados):
    primeiro = True
    for chave in entrevistados:
        pessoa = entrevistados[chave]
        if primeiro:
            maiorsalario = pessoa.salario
            sexomaior = pessoa.sexo
            menorsalario = pessoa.salario
            sexomenor = pessoa.sexo
            primeiro = False
        else:
            if pessoa.salario > maiorsalario:
                maiorsalario = pessoa.salario
                sexomaior = pessoa.sexo
            if pessoa.salario < menorsalario:
                menorsalario = pessoa.salario
                sexomenor = pessoa.sexo
    print(f'Sexo do maior salario {sexomaior}')
    print(f'Sexo do menor salario {sexomenor}')

def contagem(entrevistados):
    contador = 0
    for chave in entrevistados:
        pessoa = entrevistados[chave]
        if pessoa.idade < 30 and pessoa.numFilhos > 5 and pessoa.salario < 1500:
            contador +=1
    return contador

def mulherComFilho(entrevistados):
    totalMulheres = 0
    mulherComFilho = 0
    for chave in entrevistados:
        pessoa = entrevistados[chave]
        if pessoa.sexo == 'F':
            totalMulheres +=1
            if pessoa.numFilhos > 0:
                mulherComFilho +=1
    if totalMulheres == 0:
        return 0
    percentual = (mulherComFilho / totalMulheres) * 100
    return percentual 
print('Média salarial %2f', media_salarial(entrevistados))
sexo_salario(entrevistados)
print('Pessoa <30 anos, com filhos > 5, salario < 1500', contagem(entrevistados))
print('percentual mulher com filhos', mulherComFilho(entrevistados))
