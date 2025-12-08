print("......................calculadora.........................")

try:
    numero1 = int(input("primeiro numero: "))
    numero2 = int(input("segundo numero: "))


    soma1 = numero1 + numero2
    soma2 = numero1 - numero2
    soma3 = numero1 * numero2
    soma4 = numero1 / numero2

    print(numero1, "+", numero2, "=", soma1, "\n")
    print(numero1, "-", numero2, "=", soma2, "\n")
    print(numero1, "*", numero2, "=", soma3, "\n")
    print(numero1, "/", numero2, "=", soma4, "\n")
except:
    print("Digite um numero")
