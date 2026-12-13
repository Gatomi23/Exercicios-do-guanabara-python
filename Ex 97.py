def escreva(msg):
    linha = len(msg)
    print("-=-"*linha)
    print(f"{msg:^{linha * 3}}")
    print("-=-"*linha)
linha = str(input("Qual é a logo? ")).upper()
escreva(linha)
