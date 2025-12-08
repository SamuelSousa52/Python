def contagem_regressiva(numeros):
    while True:
        print(numeros)
        numeros-=1
        if numeros < 0:
            break

contagem_regressiva(10)