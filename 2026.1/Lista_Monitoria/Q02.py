maior_valor = 0
menor_valor = 0
A = float(input("Insira um valor A:"))
B = float(input("Insira um valor B:"))
C = float(input("Insira um valor C:"))
D = float(input("Insira um valor C:"))

if A > B and A > C and A > D:
    maior_valor = A
    print(f"O maior valor foi o A {maior_valor}")
if B > A and B > C and B > D:
    maior_valor = B
    print(f"O maior valor foi o B {maior_valor}")
if C > A and C > B and C > D:
    maior_valor = C
    print(f"O maior valor foi o C {maior_valor}")
if D > A and D > B and D > C:
    maior_valor = D
    print(f"O maior valor foi o D {maior_valor}")

if A < B and A < C and A < D:
    menor_valor = A
    print(f"O menor valor foi o A {menor_valor}")
if B < A and B < C and B < D:
    menor_valor = B
    print(f"O menor valor foi o B {menor_valor}")
if C < A and C < B and C < D:
    menor_valor = C
    print(f"O menor valor foi o C {menor_valor}")
if D < A and D < B and D < C:
    menor_valor = D
    print(f"O menor valor foi o D {menor_valor}")



