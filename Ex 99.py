def numero(* num):
    quant = len(num)
    maior = max(num) if num else 0
    if maior < 0:
        maior = 0
    print("Analisando os números passados...")
    print(f"{num} foram informados {quant} valores ao todo")
    print(f"O maior valor informado foi {maior}")
numero(4, 5, 6, 9, 7, 5, 10)
numero(5, 6, 9, 15)
numero(1, 2)
numero(6)
numero()