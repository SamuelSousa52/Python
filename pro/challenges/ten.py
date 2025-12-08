print("..........................supermercado.......................")


item1 = int(input("Preço do item1: "))
quantidade1 = int(input("quantidade do item1: "))

item2 = int(input("Preço do item2: "))
quantidade2 = int(input("quantidade do item2: "))

item3 = int(input("Preço do item3: "))
quantidade3 = int(input("Preço do item3: "))

item4 = int(input("Preço do item4: "))
quantidade4 = int(input("quantidade do item4: "))


subtotal = item1 + item2 + item3 + item4 

total_quantidade = quantidade1 + quantidade2 + quantidade3 + quantidade4

tax = 3.52 

total = subtotal + tax

print("Subtotal:",subtotal,"$")
print("Tax:",tax,"$")
print("Qantidade de itens:",total_quantidade)
print("Total:",total,"$")