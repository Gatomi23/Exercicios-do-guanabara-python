time = list()
jogador = dict()
partidas = list()
while True:
    jogador.clear()
    jogador["nome"] = str(input("Nome do jogador: "))
    tot = int(input(f"Quantas partidas {jogador["nome"]} jogou? "))
    partidas.clear()
    for c in range(tot):
        partidas.append(int(input(f"     Quantos gols na partida {c+1}: ")))
    jogador["gols"] = partidas[:]
    jogador["total"] = sum(partidas)
    time.append(jogador.copy())
    perg = str(input("Deseja continuar? [S/N] ")).strip().upper()[0]
    while perg not in "SN":
        print("ERRO! Por favor, coloque S (SIM) ou N (NÃO) ")
        perg = str(input("Deseja continuar? [S/N] ")).strip().upper()[0]
    if perg not in "S":
        break
print("-="*30)
print("cos ", end="")
for i in jogador.keys():
    print(f"{i:>15}", end='')
print()
for k, v in enumerate(time):
    print(f"{k:>3} ", end="")
    for d in v.values():
        print(f"{str(d):<15}", end='')
    print()     
print("-="*40)
while True: 
    busca = int(input("Mostar dads de qual jogador? (999 para parar)"))
    if busca in 999:
        break
    if busca >= len(time):
        print(f"ERRO! Não existe jogador com código {busca}!")
    else:
        print(f"-- LEVANTAMENTO DO JOGADOR {time[busca]["nome"]}")
        for i, g in enumerate(time[busca]["gols"]):
            print(f"    No jogo {i+1} fez {g} gols.")
    print("-" * 40)
print("<<<  VOLTE SEMPRE >>>")