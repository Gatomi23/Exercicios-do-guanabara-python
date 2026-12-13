print("{:=^40}".format(" LOJAS MIGUEL "))
v = float(input("Qual é o valor das compras? R$"))
print("""FORMAS DE PAGAMENTOS
[ 1 ] à vista dinheiro/cheque
[ 2 ] à vista cartão
[ 3 ] 2x no cartão 
[ 4 ] 3x ou mais no cartão""")
o = int(input("Qual é a sua opção?"))
if o == 1:
    print("O valor das compras é de R${} e com o desconto fica R${}".format(v, (v - (v * 10 / 100))))
elif o == 2:
    print("a sua compra foi no valor de R${}, com o desconto a compra fica R${}".format(v, (v - (v * 5 / 100))))
elif o == 3:
    print("a sua compra ficou R%{}, parcelado em duas vezes fica R${} cada parcela".format(v, (v / 2)))
elif o == 4:
    print("Você fez uma compra no valor de R${} e parcelou em 3x, o valor de cada parcela é de R${} e o valor total que você terá que pagar é de R${}".format(v, (v * 1.2) / 3, (v * 1.20)))
elif o == 0 or o > 4:
    print("OPÇÃO INVALÍDA!, tente novamente")
