print("........................contagem...................")


try:
    palavra_aleatoria = input("escreva uma palavra aleatoria: ")

    if palavra_aleatoria.isnumeric() or palavra_aleatoria == "":
        print("digite uma PALAVRA")
        quit()
    

    quantidade = len(palavra_aleatoria)
    print(f"a palavra digitada tem {quantidade} caracteres!")

except ValueError:
    print("digite uma palavra")