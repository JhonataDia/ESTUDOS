"""O custo ao consumidor de um carro é a soma do preço
de fábrica com o percentual de lucro do distribuidor e
dos impostos aplicados ao preço de fábrica. Faça um
programa que receba o preço de fábrica de um veículo,
o percentual de lucro do distribuidor e o percentual de
impostos. Calcule e mostre:
a) O valor correspondente ao lucro do distribuidor;
b) O valor correspondente aos impostos;
c) O preço final do veículo."""

preco_fabrica = float(input("informe o Preço de fábrica:"))
percent_dis = int(input("Informe o percentual de lucro do destribuidor:"))
imposto = int(input("Informe o percentual dos impostos aplicados ao veículo:"))

lucro_dis = preco_fabrica * (percent_dis / 100)
valor_imposto = preco_fabrica * (imposto / 100)
preco_final = preco_fabrica + lucro_dis + valor_imposto
print(f"lucro distruibuidor: R${lucro_dis:.2f}")
print(f"O valor dos impostos: R${valor_imposto:.2f}")
print(f"Preço final do carro: R${preco_final}")