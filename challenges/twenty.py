import math
print(".......TAX/CALCULATOR........")


try:
    amount = float(input("order amount: "))
    state = input("Where are you(BR/PT/EU): ")
    state = state.lower()
    
    BR = 0.005
    BR2 = BR / 100

    PT = 0.004
    PT2 = PT / 100

    EU = 0.003
    EU2 = EU / 100
    

    if state == "br":
        soma1 = amount * BR2
        soma2 = amount + soma1
        print(f"{amount}, com taxa de {BR}")
        print(f"O total é de ${soma2}") 

    elif state == "pt":
        soma3 = amount * PT2
        soma4 = amount + soma3
        print(f"{amount}, com taxa de {PT}")
        print(f"O total é de ${soma4}") 
  
        
    elif state == "eu":
        soma5 = amount * EU2
        soma6 = amount + soma5
        print(f"{amount}, com taxa de {EU}")
        print(f"O total é de ${soma5}") 


    else:
        print("Local nao achado") 



except ValueError:
    print("insira um valor")
