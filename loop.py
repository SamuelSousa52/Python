print("...............test..................")


try: 
    while True:
        nome = input("qual o seu nome: ")
        
        if nome == "":
            print("campo vazio!")
        

        else:
            print(f"bem vindo {nome}")
            break
        
except ValueError:
    print("ERRo")        