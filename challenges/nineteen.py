print("...................BMI...................")

try:
    altura = float(input("qual a sua altura: "))
    peso = float(input("Qual o seu peso: "))

    soma_bmi = (peso / (altura * altura)) * 703
    resultado1 = soma_bmi

    if soma_bmi < 18.5:
        print(f"Seria melhor fazer uma visita ao seu medico, seu BMI esta muito baixo.")

    elif soma_bmi > 25:
        print(f"Seria melhor fazer uma visita ao seu medico, seu BMI esta muito alto.")

        alimentacao = ["ovos" , "iogurte natural", "chá verde","grão-de-bico", "Tapioca", "Batata-doce"]
        ajuda1 = input("Queres tipos de alimentaçao que podem ajudar  a baixar o BMI?(s/n): ")
        ajuda1 = ajuda1.lower()

        if ajuda1 == "s":
            for alimentos in alimentacao:
                print(alimentacao)
                break

        else:
            print("De boa, continua engordando então... BALEIA, Balofo; Big Mac;Elefante;Kong Fu Banha, A 7 Pratos de Você....")
            



    else:
        print("Estas na media.")

except ValueError:
    print("digite os valores")