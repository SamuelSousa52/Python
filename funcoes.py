import math

def fresolvente(_a,_b,_c):
    #res = {0.0, 0.0} -> (Tuple) so leitura, nao altera valores
    res = [ 0.0, 0.0 ]   # -> altera valores
    res[0] = (-1 * _b - math.sqrt(_b * _b - 4 * _a * _c)) / (2 * _a)
    res[1] =(-1 * _b + math.sqrt(_b * _b - 4 * _a * _c)) / (2 * _a) 
    return res

a = float(input("Digite o valor de A: "))
b = float(input("Digite o valor de B:"))
c = float(input("Digite o valor de C:"))

resultado = fresolvente(a,b,c)

print("Valor x0: ", resultado[0])
print("Valor x1: ", resultado[1])

