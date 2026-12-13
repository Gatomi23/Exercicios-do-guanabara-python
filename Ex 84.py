dados = list()
dados_temporarios = list()
mai = men = 0
while True:
    dados_temporarios.append(str(input("Nome:")))
    dados_temporarios.append(float(input("Peso: ")))
    if len(dados) == 0:
        mai = men = dados_temporarios[1]
    else:
       if dados_temporarios[1] > mai:
           mai = dados_temporarios[1]
           if dados_temporarios < men:
               men = dados_temporarios[1]         
    dados.append(dados_temporarios[:])
    dados_temporarios.clear()
    continuar = str(input("Deseja continuar? [S/N] ")).strip().upper()[0]
    if continuar not in "S":
        break
print("-="*30)
print(f"Ao todo, você cadastrou {len(dados)} pessoas")
print(f"O maior peso foi de {mai}KG.  Peso de", end="")
for p in dados:
    if p[1] == mai:
        print(f"[{p[0]}]", end="")
print()
print(f"O menor peso foi de {men}KG. Peso de ", end="")
for p in dados:
    if p[1] == men:
        print(f"[{p[0]}]", end="")
print()