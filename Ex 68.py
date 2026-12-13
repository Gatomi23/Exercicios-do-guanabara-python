from random import randint
v = 0
while True: 
    jogador = int(input("Digite um valor: "))
    computador = randint(1, 11)
    total = jogador + computador
    tipo = " "
    while tipo not in "PpIi":
        tipo = str(input("Você quer par ou impar[P/I]: ")).strip().upper()[0]
    print(f"Você jogou {jogador} e o computador jogou {computador}, a soma entre os dois foi {total}, ", end= '')
    print("Deu Par" if total % 2 == 0 else "Deu Impar")
    if tipo == "P":
        if total % 2 == 0:
            print("Você ganhou!!!")
            v += 1
        else: 
            print("Você perdeu")
            break
    elif tipo == "I":
        if total % 2 == 1:
            print("Você ganhou!!!")
            v += 1
        else:
            print("Você PERDEU!!!")
            break
    print("Vamos jogar novamente...")
print(f"GAME OVER, você venceu {v} vezes")