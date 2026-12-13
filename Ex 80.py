lista = list()
for c in range(0,6):
    n = int(input("Digite um valor: "))
    if c == 0 or n > lista[-1]:
        lista.append(n)
        print("Adicionando ao final da lista... ")
    else:
        pos = 0
        while pos < len(lista):
            if n <= lista[pos]:
                lista.insert(pos, n)
                print(f"Adicionado na posição {pos}")
                break
            pos += 1
print("-=" * 30)
print(f"😊 Os números digitados em ordem são: {lista}")