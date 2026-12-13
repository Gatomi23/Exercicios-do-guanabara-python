def ficha(jog="<DESCONHECIDO>", gol=0):
    print(f"O jogador {jog} fez {gol} gol(s)")

#Programa Principal
n = str(input("Nome do jogador: "))
g = str(input("Quantidades de gols: "))
if g.isnumeric():
    g = int(g)
else:
    g = 0
if n.strip() == "":
    ficha(gol=g)
else:
    ficha(n, g)