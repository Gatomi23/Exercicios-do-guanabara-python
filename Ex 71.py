print("==" *30)
print("                       BANCO CEV",)
print("==" *30)
v = int(input("Valor a ser sacado: "))
t = v
ce = 50
totce = 0
while True:
    if t >= ce:
        t -= ce
        totce += 1
    else:
        if totce > 0:
            print(f"Total de {totce} células de R${ce}")
        if ce == 50:
            ce = 20
        elif ce == 20:
            ce = 10
        elif ce == 10:
            ce = 1
        totce = 0
        if t == 0:
            break
print("==" *30)
print("Volte sempre, tenha um bom dia! ")