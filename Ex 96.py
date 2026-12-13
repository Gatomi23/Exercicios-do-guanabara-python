def area(largura, comprimento ):
    calculo = comprimento * largura
    print(f"A área de um terreno {largura:.2f} X {comprimento:.2f} é de {calculo}")



print("controle de terrenos")
print("----------------------")
l = float(input("LARGURA (m): "))
c = float(input("COMPRIMENTO (m): "))
area(l, c)