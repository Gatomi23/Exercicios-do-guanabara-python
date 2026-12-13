# Minha resposta
# c = "F"
# n = "M"
# while c == "F" and n == "M":
#     s = str(input('Informe o seu sexo [F/M]')).strip().upper()[0]
#     if s == c:
#         print("Identificação CADASTRADA, seu SEXO é F")
#     elif s == n:
#         print("Identificação CADASTRADA, seu SEXO é M")
#     else:
#         print("""ERRO!!! SEM REGISTRO
#         TENTE NOVAMENTE""")
# Resposta do Guanabara:
s = str(input("Informe o seu sexo [F/M]")).strip().upper()[0]
while s not in "MmFf":
    s = str(input("Dados inválidos, Por favor seu sexo: ")).strip().upper()[0]
print("Sexo {} registrado, Muito obrigado!".format(s))