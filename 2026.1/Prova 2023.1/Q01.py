def func1(n):
    z=[]
    for i in range(n):
        if i%2==0:
            num=(i*3)+ 4
        else:
            num=(i*2)+ 1
        z.append(num)
    return z

def func2(y, t):
    w=y[0]
    for i in range(t):
        if y[i]<w:
            w=y[i]
            m=i
    return (m,w)

#Programa Principal
x = []
a=int(input("Digite um número:"))
x=func1(a)
(b,c)=func2(x,a)
print(x)
print(b)
print(c)
