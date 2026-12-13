while True:
    n = int(input("Quer ver a tabuada de qual valor?"))
    if n < 0:
        print("Número Inválido")
        break
    print("-=-" *25)
    for c in range(1, 11):
        print(f"{n} X {c} = {n*c} ")
    print("-=-" *25)
print("Muito obrigado, até a próxima")
# eu tentei
# n = int(input("Quer ver a tabuada de qual valor?"))
# while n > 0:
#     print("-=-" *25)
#     for c in range(1, 11):
#         print(f"{n} X {c} = {n*c} ")
#     print("-=-" *25)
# print("Muito obrigado, até a próxima ")