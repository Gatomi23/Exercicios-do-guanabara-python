n1 = int(input("Primeiro número:"))
n2 = int(input("Segundo número:"))
if n1 > n2:
    print("O primeiro número que é {} é maior que o segundo número que é {}".format(n1, n2))
elif n2 > n1:
    print("O segundo número que é {} é maior que o primeiro número que é {}".format(n2, n1))   
else:
    print("Os dois número tem a mesma quantidade")