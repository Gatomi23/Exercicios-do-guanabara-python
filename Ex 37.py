num = int(input("Digite um número inteiro:"))
print("""Escolha uma das bases para a conversão 
[ 1 ]  CONVERTER PARA BINÁRIO
[ 2 ]  CONVERTER PARA OCTAL
[ 3 ]  CONVERTER PARA HEXADECIMAL""")
opção = int(input("Escolha uma opção"))
if opção == 1:
    print("O número {} em Binário fica {}".format(num, (bin(num)[2:])))
elif opção == 2:
    print("O número {} em Octal fica {}".format(num, (oct(num)[2:])))
else:
    print("O número {} em Hexadecimal fica {}".format(num, (hex(num)[2:])))