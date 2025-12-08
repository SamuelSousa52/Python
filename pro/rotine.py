print(":::::::::::::::::::Welcome::::::::::::::::::")

print("Olá samuel, aquie esta usa rotina do dia........")

horas = float(input("Que horas sao? "))

study = 8.00
study2 = 14.00


gym = 15.00
gym2 = 17.00


memories = 19.00
memories2 = 23.00


if horas >= study and study <= study2:
    print("hora de estudar")

elif horas >= gym and study <= gym2:
    print("hora de treinar")

elif horas <= memories and study <= memories2:
    print("Relembre a memoria e va dormir")

else:
    print("ERRO")