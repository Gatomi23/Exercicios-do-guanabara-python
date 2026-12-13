vc = float(input("Qual é o  valor da casa?"))
s = float(input("Quanto você ganha?"))
f = int(input("Em quantos anos vc pretende parcelar?"))
valor = vc / (f * 12)
s2 = s * 30 / 100
if valor <= s2:
    print("A prestação da casa no valor de R${:.2f} dividida ao longo desse 7 anos fica R${:.2f}, felizmente você pode pagar".format(vc, valor))
else: 
    print("Poxa infelizmente a prestação da casa fica R${:.2f}, mas você só ganha R${:.2f}, que triste você não pode bancar essa casa".format(valor, s))