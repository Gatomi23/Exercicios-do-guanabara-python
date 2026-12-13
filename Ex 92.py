from datetime import datetime
dados = {}
dados["nome"] = str(input("Nome: "))
nasc = int(input("Data de Nascimento: "))
dados["sexo"] = str(input("Sexo: [M/F]")).strip().upper()[0]
dados["idade"] = datetime.now().year - nasc
dados["ctds"] = int(input("Carteira de Trabalho (0 não tem): "))
if dados["ctds"] != 0:
    dados["contratação"] = int(input("Ano de contratação: "))
    dados["salário"] = float(input("Salário: R$"))
    if dados["sexo"] == "F":
        dados["aposentadoria"] = dados["idade"] + ((dados["contratação"] + 35) - datetime.now().year)
    if dados["sexo"] == "M":
        dados["aposentadoria"] = dados["idade"] + ((dados["contratação"] + 40) - datetime.now().year)
print("-=-="*20)
for k, v in dados.items():
    print(f"  –  {k} tem o valor {v}")