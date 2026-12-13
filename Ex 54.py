from datetime import date
a = date.today().year
totmaior = 0
totmenor = 0
for p in range(1, 8):
    n = int(input("Em que ano a {} pessoa nasceu?".format(p)))
    i = a - n
    if i >= 21:
        totmaior += 1
    else:
        totmenor += 1
print("Ao todo tivemos {} maiores de idade".format(totmaior))
print("Ao todo tivemos {} menores de idade".format(totmenor))
