import defs
numero = float(input("Digite o preço: "))
print(f"A metade de R${numero} é {defs.metade(numero, True)}")
print(f"O dobro de R${numero} é {defs.dobro(numero, True)}")
print(f"Aumentado 10%, temos {defs.aumentado(numero, 10, True)}")