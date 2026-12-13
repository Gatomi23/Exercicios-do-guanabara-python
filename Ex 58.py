from time import sleep
import random 
print("""Sou seu computador
Acabei de pensar em um número entre 0 e 10
Será que você consegue adivinhar qual foi?""")
n = random.randint(0, 10)
print(n)
c = int(input("Me diga, qual número eu escolhi?"))
p = 1
while c != n:
    print("...")
    sleep(1.5)
    p += 1
    print("Você errou, o meu número não é {}, tente denovo".format(c))
    print("...")
    sleep(1.5)
    c = int(input("Vamos me diga, qual é o meu número?"))
print("...")
sleep(1.5)
print("Poxa você acertou o meu número realmente é {} e só precisou de {} tentativas".format(n, p))