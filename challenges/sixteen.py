print("..............Legal...Driving...Age..............")


try:
    age = int(input("Qual a sua idade: "))

    if age >=18:
        print("conduçao permitida")

    else:
        print("conduçao negada, idade insuficiente")

except ValueError:
    print("Digite sua idade")