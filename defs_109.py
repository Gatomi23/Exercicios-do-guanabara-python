def metade(n=0,formato=False):
    m = n / 2
    return m if formato is False else moeda(m)

def dobro(n=0, formato=False):
    d = n * 2
    return d if formato is False else moeda(d)

def dez(n, formato=False):
    porcento = (n * 10) / 100
    p = n + porcento 

    return p if formato is False else moeda(p)

def moeda(preco=0, moeda="R$"):
    return f"{moeda}{preco}".replace(".", ",")

def diminuindo(n=0, formato=False):
     porcento = (n * 13) / 100
     p = n - porcento 
     return p if formato is False else moeda(p)