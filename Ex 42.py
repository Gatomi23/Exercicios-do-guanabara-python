t1 = int(input("Primeiro segmento: "))
t2 = int(input("Segundo segmento: "))
t3 = int(input("Terceiro segmento: "))
if t1 == t2 and t2 == t3:
    print("Os três segmentos formam um triângulo equilátero")
elif t1 < t2 and t2 == t3 or t2 < t1 and t1 == t3 or t3 < t1 and t1 == t2:
    print("Os três segmentos formam um triângulo isósceles")
elif t1 < t2 and t2 < t3 or t2 < t3 and t3 < t1 or t3 < t1 and t1 < t2:
    print("Os três segmentos formam um triângulo escaleno")
else:
    print("Os três segmentos não formam um triângulo")
    