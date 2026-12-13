m = h = w = 0
while True:
    print("-=-" *25)
    print("   CADASTRE UMA PESSOA   ")
    print("-=-" *25)
    i = int(input("Idade:"))
    s = str(input("Sexo: [F/M] ")).strip().upper()[0]
    print("-=-" *25)
    if i > 18:
        m += 1
    if s == "M":
        h += 1
    if s == "F" and i < 20:
        w += 1
    q = str(input("Quer continuar? [S/N]")).strip().upper()[0]
    if q == "N":
        break
print(f"""Total de pessoas com mais de 18 anos: {m}
Ao todo temos {h} homens cadastrado
E temos {w} mulheres com menos de 20 anos
FIM!!!""")