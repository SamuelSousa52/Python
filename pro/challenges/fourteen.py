try:
    amount = float(input("order amount: "))
    state = input("state(WI): ")
    
    tax = 5.5
    tax2 = tax / 100

    

    if state == "WI":
        soma = amount * (1 + tax2)
        print(f"{amount}, com taxa de {tax}") 
        
except ValueError:
    print("insira um valor")
