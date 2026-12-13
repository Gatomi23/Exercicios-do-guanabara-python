cont = 0
lista = list()
while True:
    lista.append(int(input("Digite um número: ")))
    cont += 1
    continuar = str(input("Deseja continuar? [S/N] ")).strip().upper()[0]
    if continuar == "N":
        break
print("-="*20)
print(f"Foram digitados {cont} números")
lista.sort(reverse=True)
print(f"Os valores em ordem decresente são {lista}")
if 5 not in lista:
    print("O valor 5 não faz parte dessa lista ")
else: 
    print("O 5 faz parte dessa lista")