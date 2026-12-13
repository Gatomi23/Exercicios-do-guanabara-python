from random import randint
from time import sleep 
itens = ("Pedra", "Papel", "tesoura")
c = randint(0, 2)
print("""Suas opções:
[ 0 ] PEDRA
[ 1 ] PAPEL 
[ 2 ] TESOURA""")
o = int(input("Qual é a sua jogada? "))
print("JO")
sleep(1)
print("KEN")
sleep(1)
print("PO!!!!!!!")
sleep(0.5)
print("-=" * 12)
print(("Computador jogou {}".format(itens[c])))
print(("O jogador jogou {}".format(itens[o])))
print("-=" * 12)
if c == 0: # Computador jogou PEDRA
    if o == 0:
        print("DEU EMPATE")
    elif o == 1:
        print("Jogador VENCEU")
    elif o == 2:
        print("Computador VENCEU")
    else: 
        print("Opção INVALÍDA")
elif c == 1: # Computador jogou PAPEL
    if o == 1:
        print("DEU EMPATE")
    elif o == 2:
        print("Jogador VENCEU")
    elif o == 0:
        print("Computador VENCEU")
    else:
        print("Opção INVALÍDA")        
elif c == 2: # Computador jogou TESOURA
    if o == 2:
        print("DEU EMPATE")
    elif o == 1:
        print("Jogador VENCEU")
    elif o == 0:
        print("Computador VENDEU")
    else:
        print("Opção INVALÍDA")