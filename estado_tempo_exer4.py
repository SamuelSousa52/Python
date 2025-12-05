def e_numerico(valor):
    try:
        float(valor)
        return True
    except:
        return False

#print(lista_estado[3])

#Importante

#O for le a lista e me diz o que esta nela uma por vez, começando pelo 0
#for lista_estado in lista_estado:
#    print(lista_estado)




#matrix
lista_estado = ['chuva', 'tempestade', 'nevoeiro', 'neve']
#                   0        1             2          3  



temperatura = input("Digite a temperatura: ")
if not e_numerico(temperatura):
    print("a temperatura digitada nao é um numero")
    quit()

tempo = input("Digite o estado do tempo: ")
tempo = tempo.lower() # Trasforma tudo em letras minusculas
             #.upper() Trasforma tudo em letras Maiusculas


flag1 = False


#vai corre a lista (lista_estado) e vai "analisa"
for lista_estado in lista_estado:
    if lista_estado in tempo: #se na lista_estado tiver alguama palavra escrita
        flag1 = True            # no "tempo", a flag1 se torna verdadeira

if flag1:
    print("vamos ficar em casa 😎")
else:
    if float(temperatura) >25:
        print("Esta calor")
    else:
        print("Esta um pouco frio, que tal ficarmos em casa?")
