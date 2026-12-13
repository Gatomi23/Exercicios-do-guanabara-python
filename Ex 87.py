num = [[], [], []]
pares = list()
valor = soma1 = soma2 = 0
for c in range(1, 10):
    valor = int(input("digite um valor: "))
    if c == 1 or c == 2 or c == 3:
        num[0].append(valor)
    if c == 4 or c == 5 or c == 6:
        num[1].append(valor)
    if c == 7 or c == 8 or c == 9:
        num[2].append(valor)
    if valor % 2 == 0:
        pares.append(valor)
        soma1 += valor
    if c == 3 or c == 6 or c == 9:
        soma2 += valor
print(f"{num[0]}")
print(f"{num[1]}")
print(f"{num[2]}")
print(f"A soma de todos os números pares: {soma1}")
print(f"A soma dos valores da terceira coluna: {soma2}")
print(f"O maior número da segunda linha: {max(num[2])}")