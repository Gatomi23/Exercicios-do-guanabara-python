r = "S"
c = 0
soma = 0
while r == "S":
    n = int(input("Digite um número: "))
    c += 1
    soma += n
    if c == 1:
        maior = n
        menor = n 
    if n > maior:
        maior = n
    if n < menor:
        menor = n
    r = str(input("Deseja continuar?[S/N]")).strip().upper()[0]
print("Você digitou {} números, com sua soma sendo {}, e  seu menor númeror é {} e o seu maior é {}".format(c, soma, menor, maior))