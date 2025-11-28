print(".................Password..Validation..................")


try:
    usuario = input("nome da conta: ")
    senha = input("qual a password: ")


    admin = "samuel" 
    password = "feliznatal"

    user1 = "carlinho"
    password1 = "9090"

    user2 = "boss"
    password2 = "thebest"

    if senha == password:
        print(f"Bem vindo de volta {usuario}")
        pass
    else:
        print("Usuario ou senha incorreta")
        quit()

except ValueError:
    print("Digite o usuario ou senha")
