A, B, C = [], [], []
print('Digite 10 números para o vetor A')
while len(A) < 10:
    try:
        num = int(input("Insira um número inteiro:"))
        A.append(num)
    except ValueError:
        print('Digite apenas números')
print('Digite 10 números para o vetor B')
while len(B) < 10:
    try:
        num = int(input("Insira um número inteiro:"))
        B.append(num)
    except ValueError:
        print('Digite apenas números')

for i in range(10):
    soma = A[i] + B[i]
    C.append(soma)
for i in range(10):
    print(f"C[{i}] = {C[i]}")