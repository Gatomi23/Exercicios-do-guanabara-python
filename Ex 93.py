from time import sleep
dados = {}
tot1 = []
while True:
    dados["nome"] = str(input("Nome do jogador: "))
    partida = int(input(f"Quantas partidas o {dados["nome"]} jogou? "))
    for c in range(partida):
            tot1.append(int(input(f"Quantidade de gols na {c+1} partida: ")))
            dados["gols"] = tot1
            dados["total"] = sum(tot1)
    perg = str(input("Deseja continuar? [S/N] ")).strip().upper()[0]
    if perg not in "S":
         break
    sleep(1)
    print("-="*20)
    print(dados)
    print("-="*20)
    sleep(1)
    for i, v in dados.items():
        print(f"O campo {i} tem o valor {v}")
        print("-="*20)
    sleep(1)
    print(f"O Jogador {dados["nome"]} jogou {partida} partidas.")
    for i,c in enumerate(dados["gols"]):
        print(f"    => Na partida {i+1}, fez {c} gols. ")
    sleep(1)
    print(f"No total de {partida} jogos, o jogador {dados["nome"]}, fez {dados["total"]} gols")