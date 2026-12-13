n = int(input("Digite um número [999 para parar] "))
q = 0
s = 0
while n != 999:
    s += n
    q += 1
    n = int(input("Digite um número [999 para parar] "))
print("Você digitou {} números e a soma entre eles é {}".format(q, s))

