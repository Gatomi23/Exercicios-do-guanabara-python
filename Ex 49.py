num = int(input("Digite o número para ver a tabuada: "))
for n in range(1, 11):
    print("{} x {:1} = {}".format(num, n, num*n))