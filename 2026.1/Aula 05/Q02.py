'''Escrever um programa que apresente as tabuadas do 2 ao 10, na forma:
Tabuada do 2
2 x 1 = 2
2 x 2 = 4
2 x 3 = 6
...
2 x 10 = 20
Tabuada do 3
3 x 1 = 3
3 x 2 = 6
3 x 3 = 9
...
3 x 10 = 30
....
Tabuada do 10'''

for i in range(2,11):
    print(f"Tabuada do {i}")
    for j in range(1,11):
        print(f"{i} x {j} = {i * j}")