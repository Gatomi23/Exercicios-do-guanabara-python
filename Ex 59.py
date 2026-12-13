from time import sleep
n1 = int(input("Digite o primeiro valor: "))
n2 = int(input("Digite o segundo valor: "))
o = 0
while o != 5:
    print("""    [ 1 ] Somar
    [ 2 ] Multiplicar
    [ 3 ] Maior
    [ 4 ] Novos números 
    [ 5 ] Sair do programa""")
    o = int(input(">>>>> Qual é a sua opção?"))
    if o == 1:
        s = n1 + n2
        print("O resuldado de {} + {} é {}".format(n1, n2, s))
    elif o == 2:
        m = n1 * n2
        print("O resuldado de {} x {} é {}".format(n1, n2, m))
    elif o == 3:
        if n1 > n2:
            u = n1
        else:
            u = n2
        print("Dentre {} é {} o maior valor é {}".format(n1, n2, u))
    elif o == 4:
        print("Informe os valores novamente: ")
        n1 = int(input("Digite o primeiro valor: "))
        n2 = int(input("Digite o segundo valor: "))
    elif o == 5:
        print("Finalizando...")
        sleep(1.5)  
    else: 
        print("""Erro! Número invalído
              Tente Novamente""") 
print("...")
sleep(1.5)
print("Fim do programa volte sempre")
        