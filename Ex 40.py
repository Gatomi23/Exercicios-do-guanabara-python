n1 = float(input("Qual é a primeira nota?"))
n2 = float(input("Qual é a segunda nota?"))
n3 = (n1 + n2) / 2 
if n3 >= 7:
    print("Tirando {} e {}, a média do aluno será {}".format(n1, n2, n3))
    print("O aluno está APROVADO!")
elif n3 >= 5 and n3 <= 6.9:
    print("O aluno tirou {} e {}, com uma média de {}".format(n1, n2, n3))
    print("O aluno está de recuperação")
else:
    print("O aluno tirou {} e {}, tendo uma média de {}".format(n1, n2, n3))
    print("O aluno infelizmente está REPROVADO!!!")