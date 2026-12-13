kg = float(input("Qual é o seu peso? (Kg) "))
a = float(input("Qual é a sua altura? "))
imc = kg / (a ** 2)
if imc < 18.5:
    print("Seu IMC é {:.1f}, você está muito abaixo do peso ideal".format(imc))
elif imc >= 18.5 and imc <= 24.9:
    print("Meu PARABENS!!!, seu IMC é de {:.1f}, você tem o peso ideal".format(imc))
elif imc >= 25 and imc <= 29.9:
    print("Nossa!, seu IMC é de {:.1f}, você já está na faixa de sobrepeso".format(imc))
elif imc >= 30 and imc <= 34.9:
    print("Já que o seu IMC é de {:.1f}, você já se enquandra como obesidade 1".format(imc))
elif imc >= 35 and imc <= 39.9:
    print("CARAMBA, seu IMC é de {:.1f}, ou seja, você tem obesidade 2".format(imc))
else:
    print("Seu caso é bem sério, já que você tem {:.1f} de IMC, ou seja, a sua obesidade é morbida".format(imc))