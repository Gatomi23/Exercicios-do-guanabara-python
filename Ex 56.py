si = 0
mi = 0
mih = 0
nv = ''
m = 0
for c in range(1, 5):
    print("----- {} PESSOA ----- ".format(c))
    n = str(input("Nome:")).strip()
    i = int(input("Idade:"))
    s = str(input("SEXO [M/F]:")).strip()
    si += i
    if c == 1 and s in "Mm":
        mih = i
        nv = n
    if s in "Mn" and i > mih:
        mih = i
        nv = n
    if s in "Ff" and i < 20:
        m += 1
mi - si / 4
print("a média de idade do grupo é de {} anos".format(mi))
print("O homem mais velho tem {} anos e se chama {}".format(mih, nv))
print("Existem {} mulheres menor de 20 anos na lista".format(m))