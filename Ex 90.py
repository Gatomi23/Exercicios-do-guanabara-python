boletim = {}
media = 0
boletim["nome"] = str(input("Nome do aluno: "))
boletim["nota"] = float(input(f"Nota do {boletim['nome']} "))
print("-="*25)
print(f'- nome é igual a {boletim["nome"]}')
print(f"- media é igual a {boletim['nota']}")
if boletim["nota"] <= 6:
    print("- situação é igual a Recuperação ")
elif boletim["nota"] < 5:
    print("- situação é igual a Reprovado ")
elif boletim["nota"] >= 7:
    print("- situação é igual a Aprovado ")
