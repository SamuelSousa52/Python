import random
print("::::::::::::::::::::::::::::::DKT::::::::::::::::::::::::::::::::::")


print("""

Wordlist para alvos em especifico.

Lingua:
      Ingles
      Portugues
      russo


""")




try:
    escolha1 = input("Em que lingua sera a wordlist?: ")
    escolha = escolha1.lower()
    wordlist_us = ["password", "qwerty", "admin", "welcome", "letmein", "monkey", "dragon", "shadow", "superman", "iloveyou", "sunshine", "princess", "football", "baseball", "trustno1", "computer", "master", "freedom", "whatever", "secret"]
    wordlist_pt = ["senha", "amor", "familia", "deus", "portugal", "123456", "solteiro", "casamento", "amigos", "pessoa", "gatinho", "cachorro", "verao", "inverno", "trabalho", "dinheiro", "felicidade", "carro", "bebida", "vitoria"]
    wordlist_rs = ["пароль", "любовь", "семья", "друг", "солнце", "котик", "мама", "папа", "деньги", "счастье", "работа", "компьютер", "свобода", "привет", "зима", "лето", "тайна", "успех", "номер", "дракон"]

    aleatorio_us = random.choice(wordlist_us)
    wordlist_us.remove(aleatorio_us)


    aleatorio_pt = random.choice(wordlist_pt)
    wordlist_pt.remove(aleatorio_pt)


    aleatorio_rs = random.choice(wordlist_rs)
    wordlist_rs.remove(aleatorio_rs)


    if escolha1 == "portugues":
        for palavra in wordlist_pt:
            print("tente essa:\n", aleatorio_pt, "\n")

            

            #escolha_2 = input("deseja mais?(y/n): ")
            #escolha_2 = escolha_2.lower()

    
            #if escolha_2 == "y":
            #    print(aleatorio_pt)
            #else:
            #    print("ok")
            break


    elif escolha1 == "ingles":
        for palavra in wordlist_us:
            print("tente essa:\n", aleatorio_us)
            #escolha_3 = input("deseja mais?(y/n): ")
            #escolha_3 = escolha_3.lower()

            #if escolha_3 == "y":
            #    print(aleatorio_us)

            #else:
            #    print("ok")
            break

    elif escolha1 == "russo":
        for palavra in wordlist_rs:
            print("tente essa:\n", aleatorio_rs)
            #escolha_4 = input("deseja mais?(y/n): ")
            #escolha_4 = escolha_4.lower()

            #if escolha_4 == "y":
            #    print(aleatorio_rs)

            #else:
            #    print("ok")
            break

    else:
        print("ERROR")
        



except ValueError:
    print("escolha uma lingua")
    quit()