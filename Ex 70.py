# Exercício Python 70: Crie um programa que leia o nome e o preço de vários produtos. 
# O programa deverá perguntar se o usuário vai continuar ou não. No final, mostre:
# A) qual é o total gasto na compra.
# B) quantos produtos custam mais de R$1000.
# C) qual é o nome do produto mais barato
g = m = w = d = 0
while True:
    print("-=-" * 25)
    print("   LOJÃO SUPER BARATÃO   ")
    print("-=-" * 25)
    c = str(input("Nome do produto: ")).strip().upper()
    p = float(input("Preço: R$"))
    d += 1
    g += p
    r = str(input("Deseja continuar: [S/N]")).strip().upper()[0]
    if p > 1000:
        m += 1
    if d == 1 or p < w:
        w = p
        b = c
    if r == "N":
        break
print(f"""O valor total gasto: R${g:.2f}
E {m} produtos custam mais de R$1000 reais
O nome do produto mais barato é {b}""")