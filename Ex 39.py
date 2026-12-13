from datetime import date
atual = date.today().year
p = input("Você é homem ou mulher?")
if p.upper() == "MULHER":
    print("Você não precisa fazer isso não")
else:
    n = int(input('Qual é o ano do seu nascimento?'))
    i = atual - n
    print("Quem nasceu em {} tem {} anos no ano de {}".format(n, i, atual))
    if i == 18:
        print("E você tem que se alistar IMEDIATAMENTE")
    elif i < 18:
        print("Você ainda não tem 18 anos, ainda faltam {} anos para o alistamento".format(18 - i))
    elif i > 18:
        s = i - 18
        print("Eita você já passou dos 18, deveria ter se alistado a {} anos atrás em {}".format(s, (atual - s)))