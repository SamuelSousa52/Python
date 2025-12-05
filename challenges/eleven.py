print("......................conversor.....................")

euro = float(input("Quantos euros? "))
dollars = float(input("Qual a taxa de câmbio? "))

cambio = 100

soma = euro * (dollars / cambio)


print("euros a uma taxa de câmbio de",soma, "dólares americanos.")