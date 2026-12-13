# f = frase
# p = Palavras
# J = Junto
# i = Inverso
# L = Letra
f = str(input("Digite a Frase: ")).strip().upper()
p = f.split()
j = ''.join(p)
i = ''
for l in range(len(j) - 1, -1, -1):
    i += j[l]
print("O inverso de {} é {}".format(j, i))
if i == j:
    print("Meus PARABENS é um palíndromo")
else:
    print("Que pena, não é um palídromo")
    