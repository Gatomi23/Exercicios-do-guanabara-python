from datetime import datetime
def voto(ano):
    idade = datetime.now().year - ano
    return idade
nascimento = float(input("Em que ano você nasceu? "))
voto(nascimento)
data = voto(nascimento)
if data <= 15:
    print(f"Você tem {data} anos, NÃO PODE VOTAR!")
elif data >= 16 and data <= 17 or data > 70:
    print(f"Você tem {data} anos, SEU VOTO É OPCIONAL!")
elif data >= 18 and data <= 70:
    print(f"Você tem {data} anos, SEU VOTO É OBRIGATORIO!")