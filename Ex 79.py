listanum = list()
while True:
    n = int(input("Digite um número: "))
    if n not in listanum:
        listanum.append(n)
    else:
        print("Valor duplicado, número não validado ")
    print("valor adicionado com sucesso ")
    per = str(input("Deseja Continuar? [S/N] ")).strip().upper()[0]
    if per == "N":
        break
print(f"Os valores digitados foram: {sorted(listanum)}")