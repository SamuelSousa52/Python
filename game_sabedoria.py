import time
import sys

print(""" 

Certamente, nobre dama (ou destemido soldado)! 
    Prepare-se, pois o desafio que temos à frente não será para os fracos de espírito.
    Pois, como um cavaleiro em busca de glória, é preciso coragem e sabedoria para enfrentar os enigmas que surgirão. 
    Com grande honra, vos convido a testar vossos conhecimentos em um quiz de perguntas gerais que exigirá mais do que simples memória – será uma batalha de astúcia e discernimento!

Este não é um caminho fácil, mas somente aqueles que têm bravura no coração e mente afiada conseguirão conquistar a vitória. 
Então, afiem suas lâminas de sabedoria e preparem-se para responder com coragem, pois o desafio começa agora! Que vença o mais sábio entre nós.

Vamos ver até onde pode chegar o seu espírito aventureiro!

      
REGRAS:
      Voê começa com 3 pontos
      Sem pontos, é impossivel continuar
      Não é permitido consultas
      Respostas escritas sem acento! (á/é)
      Se for resposta composta, junte elas, exe: Super man = Superman


Boa sorte soldado(a)

""")

try:
    nome_jogador = input("Nome do jogador(a): ")
    pontos = 3
    print("pontos iniciais: ", pontos)

    escolha1 = input("qual o maior pais do mundo?: ")
    escolha1 = escolha1.lower()

    if escolha1 == "russia":
        print("certa resposta")
        pontos = pontos + 1
        print("pontos: ", pontos)

    else:
        time.sleep(2.50)
        pontos = pontos - 1
        print("Ora, ora… parece que sua espada acertou o ar em vez do alvo!\n")
        print("Pontos: ", pontos)



    time.sleep(2.50)


    escolha2 = input("Que país tem o formato de uma bota?")
    escolha2 = escolha2.lower()

    if escolha2 == "italia":
        print("certa resposta")
        pontos = pontos + 1
        print("pontos: ", pontos)

    else:
        time.sleep(2.50)  
        pontos = pontos - 1
        print("Nem os bardos vão querer contar essa parte da sua história…\n")
        print("pontos: ", pontos)

    time.sleep(2.50)

    escolha3 = input("Quantos ossos temos no nosso corpo?: ")
    escolha3 = escolha3.lower()

    if escolha3 == "206":
        print("certa resposta")
        pontos = pontos + 1
        print("pontos: ", pontos)

    else:
        time.sleep(2.50)
        pontos = pontos - 1
        print("Se fosse uma batalha real, já estaria sem o elmo, o orgulho e talvez um sapato.\n")
        print("pontos: ", pontos)

    time.sleep(2.50)

    escolha4 = input("Qual o maior planeta do sistema solar?: ")
    escolha4 = escolha4.lower()

    if escolha4 == "jupiter":
        print("certa resposta")
        pontos = pontos + 1
        print("pontos: ", pontos)

    else:
        time.sleep(2.50)
        pontos = pontos - 1
        print("Minhas desculpas, mas essa resposta caiu do cavalo antes mesmo de começar a correr.\n")
        print("pontos: ", pontos)

    time.sleep(2.50)

    escolha5 = input("Qual o planeta mais próximo do Sol?: ")
    escolha5 = escolha5.lower()

    if escolha5 == "mercurio":
        print("certa resposta")
        pontos = pontos + 1
        print("pontos: ", pontos)

    else:
        time.sleep(2.50)
        pontos = pontos - 1
        print("Até o escudeiro mais sonolento teria acertado esta!\n")
        print("pontos: ", pontos)

    time.sleep(2.50)

# ------------------------- gameOver-------------------------
    if pontos == 0:
        print("pontos insuficientes")
        sys.exit()
#----------------------------------------------------------------

    time.sleep(2.50)

    escolha6 = input("Quantos continentes existem?: ")
    escolha6 = escolha6.lower()

    if escolha6 == "6":
        print("certa resposta")
        pontos = pontos + 1
        print("pontos: ", pontos)

    else:
        time.sleep(2.50)
        pontos = pontos - 1
        print("Oh céus! Essa resposta foi mais torta que flecha disparada por goblin bêbado.\n")
        print("pontos: ", pontos)

    time.sleep(2.50)


    escolha7 = input("""
Kryptonita é a fraqueza de qual super-herói?
                     
a) Batman
b) Hulk
c) Super-Homem
d) Capitão América
e) Flash
                     
:""")
    escolha7 = escolha7.lower()

    
    if escolha7 == "c":
        print("certa resposta")
        pontos = pontos + 1
        print("pontos: ", pontos)

    else:
        time.sleep(2.50)
        pontos = pontos - 1
        print("Sinto dizer, mas sua honra tropeçou e caiu em plena praça pública.\n")
        print("pontos: ", pontos)


    time.sleep(2.50)

    escolha8 = input("O que é maior: gigabyte ou megabyte?: ")
    escolha8 = escolha8.lower()

    if escolha8 == "gigabyte":
        print("certa resposta")
        pontos = pontos + 1
        print("pontos: ", pontos)

    else:
        time.sleep(2.50)
        pontos = pontos - 1
        print("Se conhecimento fosse armadura, essa aí tinha um furo do tamanho de um dragão.\n")
        print("pontos: ", pontos)


    time.sleep(2.50)

# ------------------------- gameOver-------------------------
    if pontos == 0:
        print("pontos insuficientes")
        sys.exit()
#--------------------------------------------------------------


    escolha9 = input("O que os pandas comem?: ")
    escolha9 = escolha9.lower()


    if escolha9 == "bambu":
        print("certa resposta")
        pontos = pontos + 1
        print("pontos: ", pontos)

    else:
        time.sleep(2.50)
        pontos = pontos - 1
        print("Coragem você tem… já precisão, ainda estamos trabalhando nisso.\n")
        print("pontos: ", pontos)


    time.sleep(2.50)


    escolha10 = input("""
Quantos andares tem o maior prédio do mundo?
a) 100
b) 200
c) 163
d) 25
e) 50

:""")
    escolha10 = escolha10.lower()

    
    if escolha10 == "c":
        print("certa resposta")
        pontos = pontos + 1
        print("pontos: ", pontos)

    else:
        time.sleep(2.50)
        pontos = pontos - 1
        print("Essa doeu mais que treino de espada às seis da manhã.\n")
        print("pontos: ", pontos)


    time.sleep(2.50)

# ------------------------- gameOver-------------------------
    if pontos >= 5:
        print("Pontuação maior de 5")
    
    else:
        print("para passar para a proxima fase, é nescessario uma pontuaçao superior a 5")
        sys.exit()
#--------------------------------------------------------------


    print("Muito bom. Se chegaste até aqui, és um gênio................." \
    "Vamos subir o nivel das perguntas............ GOOD LUCK" \
    "" \
    "Ao acertar uma pergunta, agora ganhas 2 pontos, mas ao errar....")
    time.sleep(2.40)

    print("Perdes 5 pontos")


    escolha11 = input("""

Quem foi a única pessoa na história a receber o Prêmio Nobel em áreas científicas diferentes?

a) Albert Einstein
b) Linus Pauling
c) Mahatma Gandhi
d) Marie Curie
e) Stephen Hawking

:""")
    escolha11 = escolha11.lower()
    
    
    if escolha11 == "d":
        print("CERTA RESPOSTA")
        pontos = pontos + 2
        print("pontos: ", pontos)

    else:
        time.sleep(2.50)
        pontos = pontos - 5
        print("Nem o mago da aldeia conseguiria transformar isso em acerto.\n")
        print("pontos: ", pontos)

    time.sleep(2.50)


# ------------------------- gameOver-------------------------
    if pontos == 0:
        print("pontos insuficientes")
        sys.exit()
#----------------------------------------------------------------



    escolha12 = input("""
Qual o país mais novo do mundo?

a) Timor Leste
b) Kosovo
c) Montenegro
d) Sudão do Sul
e) Palau

:""")
    escolha12 = escolha12.lower()
    
    
    if escolha12 == "d":
        print("CERTA RESPOSTA")
        pontos = pontos + 2
        print("pontos: ", pontos)

    else:
        time.sleep(2.50)
        pontos = pontos - 5
        print("A resposta certa estava perto… mas você decidiu viajar para outro reino.\n")
        print("pontos: ", pontos)
    

    time.sleep(2.50)


# ------------------------- gameOver-------------------------
    if pontos == 0:
        print("pontos insuficientes")
        sys.exit()
#----------------------------------------------------------------

    print("Com grande honra e alegria, anuncio vossa gloriosa vitória!\n Parabéns bravo aventureiro(a)", nome_jogador, "— pois superastes cada enigma com a astúcia de um sábio e a coragem de um verdadeiro herói.\n Muitos entram no caminho do desafio, mas poucos chegam ao seu fim com tamanha dignidade.\n Hoje, vosso nome ecoa como o de alguém que enfrentou provações difíceis e delas saiu triunfante!\n Que todos os bardos cantem vossos feitos, que os salões do castelo ressoem aplausos,\n e que vossa mente permaneça tão afiada quanto a lâmina de um cavaleiro lendário.\n Erguestes o estandarte da vitória.\n E o reino inteiro saúda vossa conquista!")

except:
    print("ERRO")
    sys.exit()


