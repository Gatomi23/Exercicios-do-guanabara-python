from datetime import date
n = int(input("Em que ano você nasceu?"))
d = date.today().year
s = d - n
if s <= 9:
    print("Você, meu camarada tem {} anos, logo é um atleta mirin".format(s))
elif s > 9 and s <= 14:
    print("Meu rapaz, tu tem {} anos, tipo só isso? Bom você é um atleta Infantil".format(s))
elif s > 14 and s <= 19:
    print("Você tem {} anos e é um atleta Junior".format(s))
elif s > 19 and s <= 25:
    print("Eeee meu chapa vc tem {} anos e é um atleta Sênior".format(s))
else:
    print("Você tem {} anos e é um atleta Master".format(s))