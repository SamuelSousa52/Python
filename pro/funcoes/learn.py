#def minha_funcao():
#    nome = "samuel"
#    idade = 65
#    print(f"Essa é minha primeira funçao, {nome} com {idade} anos")
#    return nome # basicamente o (return nome), "deixa" voce usar a variavel nome fora da DEF
#resultado_nome = minha_funcao()

#def somar(n1, n2):
#    resultado = n1 + n2
#    print(f"A soma é igual a {resultado}")
#    return resultado

#resultado_somar = somar(6, 6)
#resultado_nome = minha_funcao()

def verificar_par(numero):
    if numero %2 == 0:
        print(f"{numero} é numero par")
    else:
        print(f"{numero} é numero impar")

verificar_par(6)


# o (*numero) serve para que possamos colocar um quantidade indefinida de numeros
#def somar_lista(*numero):
#    print(numero)

#somar_lista(1,4,2,3,34,2,3)



#def soma_listas(*numeros):
#    resultado = 0
#    for numero in numeros:
#        resultado += numero
#    return resultado



#soma_total = soma_listas(2,2,10,1)
#print(f"o resultado da lista é igual a {soma_total}")




def calcular_media(*notas):
    quantidade = len(notas)
    soma = 0
    for numeros in notas:
        soma += numeros
    media = soma / quantidade
    return media

resultado_final = calcular_media(7, 2, 4, 9)
print(f"Sua media final foi de {resultado_final}")




def informacoes_pessoais(**informacoes):
    for chaves, valor in informacoes.items(): #Basicamente organiza a saida no terminal
        print(f"{chaves}: {valor}")

informacoes_pessoais(nome="samuel", idade=20, cor="levementeEscuro")



