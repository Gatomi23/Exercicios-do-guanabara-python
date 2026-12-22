import defs
numero = float(input("Digite o preço: "))
print(f"A metade de {defs.moeda(numero)} é {defs.metade(numero, True)}")
print(f"O dobro de {defs.moeda(numero)} é {defs.dobro(numero, True)}")
print(f"Aumentado 10%, temos {defs.aumentado(numero, 10, True)}")
print(f"Diminuidno 13%, temos {defs.diminuindo(numero, 13, True)}")