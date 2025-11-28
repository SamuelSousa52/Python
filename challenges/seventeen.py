import sys
print("..........Blood...Alcohol...Calculator.........")


try:
    A = float(input("total of alcohol consumed: "))
    W = float(input("body weight in pounds: "))

    genero = input("homem ou mulher? ")
    genero = genero.lower()

    r = 0.73
    r_woman = 0.66

    H = float(input("number of hours since the last drink: "))

    if genero == "homem":
        BAC1 = (A * 5.14 / W * r) - .015 * H
        print(f"Seu BAC é {BAC1}")

        if BAC1 > 0.05:
            print("Valor alto, nao dirija.")
            sys.exit()

        else:
            pass

        pass

    elif genero == "mulher":
        BAC = (A * 5.14 / W * r_woman) - .015 * H
        print(f"Seu BAC é {BAC}")

        if BAC > 0.05:
            print("Valor alto, nao dirija.")
            sys.exit()

        else:
            pass

    else:
        print("ERRO")

except ValueError:
    print("digite algo!")

    
#BAC = (A * 5.14 / W * r) - .015 * H
#print(BAC)