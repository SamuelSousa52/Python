print("1 valor")                  
a=input()

try:     # Coloque um numero, se nao for "except", imprima "nao foi inserido um numero".
    a1=int(a)
except ValueError:
    print ("nao foi inserido um numero")
    quit()
    
print("2 valor")
b=input()

try:
    b1=int(b)
except ValueError:
    print ("nao foi inserido um numero")
    quit()

print("3 valor")
c=int(input())

try:
    c1=int(c)
except ValueError:
    print ("nao foi inserido um numero")
    quit()

                                  # o "str" serve par transformar numeros em texo, assim conseguindo imprimir texto com numero!
print ("Resultado de (a+b)*c):" + str((a1+b1)*c1))


