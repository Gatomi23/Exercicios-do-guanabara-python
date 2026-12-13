from math import factorial
n = int(input("Qual número você quer fatorar?"))
c = n
s = factorial(n)
print("Calculando {}! = ".format(n), end='')
while c > 0:
    print("{}".format(c), end='')
    print(" x " if c > 1 else " = ", end='')
    c -= 1
print("{}".format(s))
