import defs_108
numero = float(input("Digite o preço: "))
print(f"A metade de {defs_108.moeda(numero)} é {defs_108.moeda(defs_108.metade(numero))}")
print(f"O dobro de {defs_108.moeda(numero)} é {defs_108.moeda(defs_108.dobro(numero))}")
print(f"Aumentado 10%, temos {defs_108.moeda(defs_108.dez(numero))}")