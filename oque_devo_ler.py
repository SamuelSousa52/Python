import sys
import random
import time
print("[......................................livraria_Sousas.............................]")

print("""
                                                
                                           +------------+
                                           |   LIVRO    |
                                           |    📖      |
                                           +------------+

Bem-vindo, nobre visitante!
Que honra receber-vos neste humilde refúgio de histórias e sabedoria. 
Atravessastes o portal e adentrastes um reino onde as palavras dançam nas páginas e os sonhos ganham vida. 
Aqui, cada livro aguarda pacientemente por vossas mãos, pronto a revelar mundos distantes e aventuras sem fim.
      

Categorias disponíveis:
    🥰Romance    | 🦹🏽‍♂️Ficção Científica (digite "fc")    | 🥋Ação (digite "Acao")     | 🫀Drama    | 🙏Cristão (digite "Cristao") | 😂Comédia (digite "Comedia")
      
Para escolher vossa leitura, basta escrever a categoria desejada e as opções de livros se revelarão diante de vós.
Com toda a devoção, vossa biblioteca



    
""")

try:
    
    biblioteca_aleatoria = ["shadow slave", "O Dia Em Que te Esqueci", "A Biblioteca Da Meia Noite", "As Aventuras do Capitão Cueca"]
    
    livro_aleatorio = input("Deseja que recomendemos um livro?(s/n): ")
    livro_aleatorio = livro_aleatorio.lower()
    livro_sorteado = random.choice(biblioteca_aleatoria)
    

    if livro_aleatorio.lower() != "n":
        print("Fortemente recomendado por muitos, o se livro será...\n", livro_sorteado)
        sys.exit()
        
    
    else:
        print("Abrindo buscador..............\n\n\n")
    
    


    time.sleep(1.50)


    escolha = input("O que deseja ler hoje?🕵🏻: ")
    escolha = escolha.lower()


    romance = ["Orgulho e Preconceito", "Como Eu Era Antes de Você", "O Morro dos Ventos Uivantes", "Anna Kariênina", "Um Dia", "A Culpa é das Estrelas", "P.S. Eu Te Amo", "E Não Sobrou Nenhum", "O Amor nos Tempos do Cólera", "Outlander"]

    fc = ["Duna", "Fundação", "Neuromancer", "2001: Uma Odisseia no Espaço", "O Fim da Infância", "Snow Crash", "O Homem do Castelo Alto", "Eternidade por um Fio", "O Jogo do Exterminador", "Fahrenheit 451"]

    acao = ["O Código Da Vinci", "A Identidade Bourne", "O Agente Secreto", "Zona de Perigo", "Jack Reacher: Um Tiro", "A Caçada ao Outubro Vermelho", "O Sobrevivente", "Inferno", "O Lobo de Wall Street", "Jurassic Park"]

    drama = ["As Vantagens de Ser Invisível", "A Menina que Roubava Livros", "O Sol é Para Todos", "O Diário de Anne Frank", "O Grande Gatsby", "A Estrada", "A Metamorfose", "Cem Anos de Solidão", "O Pequeno Príncipe", "O Velho e o Mar"]

    cristao = ["O Peregrino", "Em Seus Passos o Que Faria Jesus?", "Cartas de um Diabo a seu Aprendiz", "O Caso Cristo", "A Cabana", "O Poder da Mulher que Ora", "Mere Christianity", "A Batalha de Todo Homem", "O Deus Pródigo", "A Cruz e o Punhal"]
    
    comedia = ["O Guia do Mochileiro das Galáxias", "O Auto da Compadecida", "Diário de um Banana", "Os Suburbanos", "As Mentiras de Locke Lamora (humor sarcástico)", "O Mundo de Sofia (versão humorada infantil)", "A Praça é Nossa Histórias Não Contadas", "Me Talk Pretty One Day", "Good Omens", "A Grande Arte de Ser Feliz (humor leve)"]



    if escolha == "romance":
        for romance in romance:
            time.sleep(2.50)
            print("\n", romance, "\n")
            #print(random.choices(romance))

            
            

    elif escolha == "fc":
        for fc in fc:
            time.sleep(2.50)
            print("\n", fc, "\n")

    elif escolha == "acao":
        for acao in acao:
            time.sleep(2.50)
            print("\n", acao, "\n")
    

    elif escolha == "drama":
        for drama in drama:
            time.sleep(2.50)
            print("\n", drama, "\n")

    elif escolha == "cristao":
        for cristao in cristao:
            time.sleep(2.50)
            print("\n", cristao, "\n")  

    elif escolha == "comedia":
        for comedia in comedia:
            time.sleep(2.50)
            print("\n", comedia, "\n")

    else:
        print("ERRO")

except ValueError:
    print("nao foi encontra essa categoria\n Se estiver em duvida releia a info...")


print("........................................................................")
print("""
Proxima atualização:
      Escolher dois generos de livro ao mesmo tempo, mas em vez de ser uma lista de livros,
      recomendar um livro do genero escolhido

""")
time.sleep(3.50)

