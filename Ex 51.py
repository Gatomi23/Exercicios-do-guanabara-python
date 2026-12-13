pri = int(input("Primeiro termo: "))
ra = int(input("Razão: "))
de = pri + (11 - 1) * ra
for c in range(pri, de, ra):
    print("{}".format(c), end=" - ")
print("ACABOU")