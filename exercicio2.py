print ("primeiro numero: ")
try:
    a=int(input())
except ValueError:
    print ("nao foi inserido um numero validao")
    quit()


print ("segundo numero: ")

try:
    b=int(input())
except ValueError:
    print ("ano foi inserido um numero valido")
    quit()
    

print ("resultado da soma: " + str(a+b))
print ("resultado da substraçao: " + str(a-b))
print ("resultado da multiplicaçao: " + str(a/b))

if b!=0 and a!=0:
    print ("resultado da divisao: " + str(a/b))
else:
    print ("numero nao se pode dividir por zero!")
    









#!= diferente
#== igual
# > maior
# >= maior ou igual
# < menor
# <= menor ou igual
#
# tabelas de logicas
# AND > conjunçao


#cond1     and       cond2

# v         v          >V
# v         f          >F
# f         v          >F
# f         f          >F
 
 
 
# cond1      or      cond2

# v         v          >V
# v         f          >v
# f         v          >v
# f         f          >F
 
 
 
 #not > navegaçao
 # a = false
 # b = not a > b=true
