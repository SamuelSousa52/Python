from datetime import datetime

data = datetime.now()

ano = data.year
mes = data.month
dia = data.day
hora = data.hour
minuto = data.minute
segundo = data.second

print (f"{hora}:{minuto}:{segundo}")


datastring="[29/may/2021:19:30:48 +0100]"

datas=datastring[1:12]
print(datas)

data1=datetime.strptime(datas,"%d/%b/%Y")

print(data1)

dia=datastring[1:3]
mes=datastring[4:7]
ano=datastring[8:12]
hora=datastring[13:15]
minuto=datastring[16:18]
segundo=datastring[19:21]

print(dia)
print(mes)
print(ano)
print(hora)
print(minuto)
print(segundo)

data=datetime(int(ano), int(5), int(dia), 
              int(hora), int(minuto), int(segundo))

print(data)

datastring="05-12-2025"
