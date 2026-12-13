from time import sleep
num = [[], []]
valor = 0
for c in range(1, 8):
    valor = int(input(f"Digite o {c} valor: "))
    if valor % 2 == 0:
        num[0].append(valor)
    else:
        num[1].append(valor)
print("-="*10)
sleep(0.5)
num[0].sort()
print(f"Os números pares são: {num[0]}")
print("-"*10)
sleep(0.5)
num[1].sort()
print(f"Os números impares são {num[1]}")