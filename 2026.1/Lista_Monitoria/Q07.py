habitantes_A = 80000
habitantes_B = 200000
anos = 0

while habitantes_B >= habitantes_A:
    crescimento_A = habitantes_A * 0.03
    crescimento_B = habitantes_B * 0.015
    habitantes_B += crescimento_B
    habitantes_A += crescimento_A
    anos += 1

print(f"Levaram {anos} anos para que a população de ultrapassasse ou se igualasse a B")