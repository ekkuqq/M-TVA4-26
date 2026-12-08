
# -*- coding: utf-8 -*-

while True:
    try:
        # 2 naturaalarvude summa
        # Küsib kasutajalt arvu A
        A = int(input("Sisesta arv A: "))

        # Kontrollib, et arv oleks positiivne
        if A < 1:
            print("Palun sisesta positiivne naturaalarv!")

        else:
            # Määrab summa väärtuseks 0
            summa = 0

            for i in range(1, A + 1):
                summa += i

            print("Summa on:", summa)

            # 4 ruudud vahemikus 10-20
            for i in range(10, 21):
                print(i, "ruut on", i ** 2)

            # 8 teisendustabel tollid/cm
            print("Tollid\tsentimeetrid")

            for toll in range(1, 21):
                cm = toll * 2.5
                print(toll, "\t", cm)

            # 13 naturaalarvud 100-1000, mis jaguvad 7-ga
            arv = 0
            summa = 0

            for i in range(100, 1001):
                if i % 7 == 0:
                    print(i)
                    arv += 1
                    summa += i

            print("Arvude kogus:", arv)
            print("Arvude summa:", summa)

            # 15 minilotterii
            import random

            # Arvuti valib juhusliku arvu vahemikus 1 kuni 10
            salaarv = random.randint(1, 10)

            # Katsete loenduri algväärtus
            katsed = 0

            print("Tere tulemast minilotterii programmi!")
            print("Arva ära arv vahemikus 1 kuni 10.")

            # Tsükkel kestab seni, kuni kasutaja arvab õigesti
            while True:
                try:
                    # Küsib kasutajalt arvu
                    pakkumine = int(input("Sisesta oma pakkumine: "))

                    # Kontrollib, et arv oleks vahemikus 1-10
                    if pakkumine < 1 or pakkumine > 10:
                        print("Palun sisesta arv vahemikus 1 kuni 10!")
                        continue

                    # Suurendab katsete arvu
                    katsed += 1

                    # Kontrollib, kas arv on õige
                    if pakkumine == salaarv:
                        print("Tubli! Arvasid õigesti!")
                        break

                    elif pakkumine < salaarv:
                        print("Salaarv on suurem!")

                    else:
                        print("Salaarv on väiksem!")

                except ValueError:
                    print("Viga! Palun sisesta arv, mitte tähti.")

            # Väljastab katsete arvu
            print("Arvasid õigesti", katsed, "katsega!")

    except ValueError:
        print("Viga! Palun sisesta arv, mitte tähti või muid sümboleid.")

    # Küsib, kas kasutaja soovib programmi korrata
    vastus = input("Kas soovid programmi uuesti käivitada? (jah/ei): ")

    if vastus.lower() != "jah":
        print("Programm lõpetab töö!")
        break
