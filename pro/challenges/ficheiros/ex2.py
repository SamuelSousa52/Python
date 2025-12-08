# print("Dig. a Temperatura:")
# temp=int(input())
 
# match temp:
    # case t if t>50:
        # print("Não convem!")
    # case t if 26< t <50:
        # print("Está calor!")
    # case t if 5< t <=26:
        # print("Está ameno!")
    # case t if 0< t <=5:
        # print("Está fresquinho!")
    # case _:
        # print("Está um gelo!")
# print("\n\nDig. a codigo:")
# cod=int(input())
 
# match cod:
    # case 1:
        # print("mau")
    # case 2:
        # print("suficiente")
    # case 3:
        # print("bom")
    # case 4:
        # print("muito bom")
    # case _:
        # print("indefinido")
print("\n\nDig. a codigo:")
cod=input()
 
match cod:
    case "A":
        print("mau")
    case "B":
        print("suficiente")
    case "C":
        print("bom")
    case "D":
        print("muito bom")
    case _:
        print("indefinido")