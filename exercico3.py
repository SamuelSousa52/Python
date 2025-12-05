import random
import time

print("..........................jogo de adinvinha........................")


print("""

Bem vindo ao jogo de adinvinha....
O jogo tem tres rodadas onde deves acertar todos os numeros.
A cada vitoria, receberas uma curiosida, a ultima é a melhor!!!
      
      
1º = de 0 a 5
2º = de 5 a 10
3º = de 100 a 110
      
Boa sorte.

""")





while True:
    try:
        a = random.randint(0,5)
        inserir_tentativa1 = int(input("qual numero estou pensando?: "))

        if inserir_tentativa1 == a:
            print("acertou!!!", "\nO numero era", a)
            break
    except:
        print("digite um numero")
        quit()


    
print("""

Muito bom, temos um candidato a vitorioso aqui!!
      
Primeira curiosidade:
    Cada vez que você aprende algo novo, seu cérebro cria novas conexões 
    entre neurônios. Quanto mais você pratica, mais fortes essas conexões 
    ficam. Você literalmente muda sua mente a cada descoberta!
    Nunca pare de aprender, nunca pare de crescer! 
      

Iniciando segunda rodadea
.
.
.
.      
""")
time.sleep(2.50)

while True:
    try:
        b = random.randint(5,10)
        inserir_tentativa2 = int(input("e agora?: "))

        if inserir_tentativa2 == b:
            print("mais uma vitoria!!!", "\nO numero era ", b)
            break
    except: 
            print("digite um numero")
            quit()


print("""

Nao esta a espera que chegasse ate aqui, incrivel.!!
      
segunda curiosidade:
      
    Sorrir usa menos músculos do rosto do que franzir a testa! Além disso, 
quando você sorri, seu cérebro libera substâncias que te fazem sentir 
feliz. É quase como mágica - sorrir te faz mais feliz!

Continue sorrindo, campeão(ã)!
      

      

Mas sera que consegues adivinhar o ultimo numero?

Iniciando terceira rodadea
.
.
.
.      
""")
time.sleep(4.50)





while True:
    try:
        c = random.randint(100,110)
        inserir_tentativa3 = int(input("Ultimo numero: "))

        if inserir_tentativa3 == c:
            print("Impressionate!!!", "\nO numero era", c)
            break
    except: 
            print("digite um numero")
            quit()


print("""

Magnífica vitória, nobre jogador(a)! 
    Vossa sagacidade é digna dos grandes sábios do reino!
        Permiti-me inclinar-me diante de tamanha maestria! 

""")
time.sleep(5.30)

print("""

Como foi prometido, quem chegasse até o final desse jogo, teria um prêmio. 

Eis sua recompensa de conhecimento:

O número zero foi uma das maiores invenções da humanidade! Criado na Índia 
antiga, ele revolucionou a matemática. Antes disso, fazer cálculos complexos 
era quase impossível. Às vezes, o "nada" é tudo que precisamos!

Leve essa pérola de sabedoria consigo! 



""")