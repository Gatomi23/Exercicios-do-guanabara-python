lista = list()
lista1 = list()
lista2 = list()
while True:
    numero = int(input("Digite um número: "))
    lista.append(numero)
    if numero % 2 == 0:
        lista1.append(numero)
    if numero % 2 == 1:
        lista2.append(numero)
    continuar = str(input("Deseja continuar? [S/N] ")).strip().upper()[0]
    if continuar == "N":
        break
print(f"""Primeira Lista: {lista}
Segunda Lista: {lista1}
Terceira Lista: {lista2}""")