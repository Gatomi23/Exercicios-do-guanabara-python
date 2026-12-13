num = [[], [], []]
valor = 0
for c in range(1, 10):
    valor = int(input("digite um valor: "))
    if c == 1 or c == 2 or c == 3:
        num[0].append(valor)
    if c == 4 or c == 5 or c == 6:
        num[1].append(valor)
    if c == 7 or c == 8 or c == 9:
        num[2].append(valor)
print(f"{num[0]}")
print(f"{num[1]}")
print(f"{num[2]}")
    
    