from time import sleep
def contagem(inicio, fim, pulando):
    if pulando !=1:
        pulando = -pulando
    print("-==-"*10)
    print(f"Contagem de {inicio} até {fim} de {pulando} em {pulando}")
    for b in range(inicio, fim+1, pulando):
        print(b, end=" ", flush=True)
        sleep(0.5)
    print("FIM!")
    print("-==-"*10)


contagem(1, 10, 1)
contagem(10, 0, 7)
print("Agora é sua vez de personalizar a contagem")
i = int(input("Inicio: "))
f = int(input("Fim: "))
p = int(input("Passo: "))
contagem(i, f, p)
