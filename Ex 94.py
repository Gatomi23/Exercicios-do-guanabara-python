galera = list()
pessoa = dict()
soma = media = 0
while True:
    pessoa.clear()
    pessoa["nome"] = str(input("Nome: "))
    pessoa["sexo"] = str(input("Sexo: [F/M] ")).strip().upper()[0]
    while pessoa["sexo"] not in "MF":
        print("ERRO! digite F (FEMININO) M (MASCULINO)")
        pessoa["sexo"] = str(input("Sexo: [F/M] ")).strip().upper()[0]
    pessoa["idade"] = int(input("Idade: "))
    soma += pessoa["idade"]
    galera.append(pessoa.copy())
    resp = str(input("Deseja continuar? [S/N]")).strip().upper()[0]
    while resp not in "SN":
        print("ERRO! Responda apenas S (SIM) ou N (NÃO)")
        resp = str(input("Deseja continuar? [S/N]")).strip().upper()[0]
    if resp in "N":
        break
media = soma / len(galera)
print("-=-="*20)
print(f"Ao todo temos {len(galera)} pessoas cadastradas. ")
print(f"A média de idade é de {media:3.1f} anos ")
print("      => MULHERES CADASTRADAS <=")
for  p in galera:
    if p["sexo"] == "F":
        print(f"          => {p["nome"]} <=")
print("    => NOMES DAS PESSOAS MAIS VELHAS QUE A MÉDIA <=")
for c in galera:
    if c["idade"] > media:
        print(f"            => {c["nome"]} <=")