print("..........pratica............")



try:
    def ulitizador_login():
        nome = input("Seu nome: ")
        idade = int(input("Sua idade: "))

        print(f"bem vindo {nome} com  {idade} anos")
        return nome

    login = ulitizador_login()

    def biblioteca():
        livros = ["os dois", "afinal que foi", "pode ser", "cobra", "python"]
        return livros
    

    biblioteca_geral = biblioteca()


    def escolha_livro():
        escolha = input("o que deseja ler hoje: ")


        if escolha == biblioteca_geral:
            print("Temos esse livro")

        else:
            print("nao foi achado!")
            
except ValueError:
    print("ERRO")

