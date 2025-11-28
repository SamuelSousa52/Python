print(".....................arrredondamento.......................")

import math

largura = int(input("Qual a largura do ambiente em pés: "))
altura = int(input("Qual a altura do ambiente em pés: "))

soma = altura * largura
galao = 250
soma2 = soma / galao


#Arredonda o resultado da soma2
print(math.ceil(soma2))



