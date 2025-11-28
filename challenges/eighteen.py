print("................celsius/Fareh.................")

escolha = (input("Pressione a tecla c (celsius) ou f (Faherenheint): "))
escolha = escolha.lower()

if escolha == 'c':
    celsius1 = int(input("qual a temperatura em Faherenheit: "))
    

    soma1 = (celsius1 - 32) * 5
    soma2 = soma1 / 9
    
    


    print(f"A temperatura é de {soma2} celsius.")
    quit()


elif escolha == 'f':
    faherent = int(input("qual a temperatura em celsius: "))

    soma3 = faherent * 9 / 5
    soma4 = soma3 + 32


    print(f"A temperatura é de {soma4} Faherenheit.")
    quit()


else:
    print("ERRo")
    quit()


