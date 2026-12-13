cont = "zero", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez", "onze", "doze", "treze", "quartoze", "quinze", "dezesseis", "dezessete", "dezoito", "dezenove", "vinte"
while True:
    num = int(input("Digite um número entre 0 e 20: ")) 
    print("Tente novamente...", end=' ')
    if 0 <= num <= 20:
        break 
print(f"Você digitou o número {cont[num]}")
while True:
    per = str(input("Você quer continuar? [S/N] ")).strip().upper()[0]
    if per == "N":
        print("Muito obrigado! ")
    num = int(input("Digite um número entre 0 e 20: ")) 
    if 0 <= num <= 20:
        break 
print(f"Você digitou o número {cont[num]}")