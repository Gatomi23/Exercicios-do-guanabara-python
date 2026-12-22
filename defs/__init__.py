def dobro(n=0, formato=False):
    d = n * 2
    return d if formato is False else moeda(d)

def metade(n=0, formato=False):
    j = n / 2
    return j if formato is False else moeda(j)

def aumentado(n=0, t=0, formato=False):
    porcento = (n * t) / 100
    p = n + porcento 

    return p if formato is False else moeda(p)

def moeda(preco=0, moeda="R$"):
    return f"{moeda}{preco}".replace(".", ",")



def diminuindo(n=0, t=0, formato=False):
     porcento = (n * t) / 100
     p = n - porcento 
     return p if formato is False else moeda(p)

def resumo(preco=0, taxa=10, taxar=5):
    print("-="*30)
    print("RESUMO DO VALOR".center(60))
    print("-="*30)
    print(f"Preço analisado: \t{moeda(preco)}")
    print(f"Dobro do preço: \t{dobro(preco, True)}")
    print(f"Metade do preço: \t{metade(preco, True)}")
    print(f"{taxa}% de aumento: \t{aumentado(preco, taxa, True)}")
    print(f"{taxar}% de redução: \t{diminuindo(preco, taxar, True)}")
    print(f"-="*30)

def leiadinheiro(msg):
    valido = False
    while not valido:
        entrada = str(input(msg)).replace(",", ".").strip()
        if entrada.isalpha() or entrada == '':
            print(f'ERRO!!! \"{entrada}\" é um preço invalida')
        else:
            valido = True
            return float(entrada)