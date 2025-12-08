def maior_numero(lista_de_numero):
    maior_numero = lista_de_numero[0]
    for numero in lista_de_numero:
        if numero > maior_numero:
            maior_numero = numero
    return maior_numero


lista = [2,5,2,7,5,9,3]
maior_numero_da_lista = maior_numero(lista)
print(f"o maior numero da lista é {maior_numero_da_lista}")