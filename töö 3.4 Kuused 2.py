
# Ülesanne Kuused 2 - Paaritute arvude korrutamine.

jätka = "jah"

while jätka == "jah":

    # Küsime kasutajalt sisendarvu R.
    sisend = input("Sisesta arv R: ")

    # Kontrollime, kas sisestatud väärtus on täisarv.
    while not sisend.lstrip("-").isdigit():
        print("Vigane sisend! Palun sisesta täisarv.")
        sisend = input("Sisesta arv R: ")

    R = int(sisend)

    korrutis = 1

    # Arvude tsükkel vahemikus 1 kuni R.
    for arv in range(1, R + 1):

        # Paaritu arvu kontroll.
        if arv % 2 != 0:
            korrutis = korrutis * arv

    # Prindime korrutise.
    print("Paaritute arvude korrutis on:", korrutis)

    # Küsime kasutajalt, kas soovib uut korrutist sisestada.
    jätka = input("Kas soovite uut korrutist sisestada? (jah/ei): ").lower()

    # Kontrollime, et vastus oleks ainult jah või ei.
    while jätka != "jah" and jätka != "ei":
        print("Vigane sisend! Palun sisesta jah või ei.")
        jätka = input("Kas soovite uut korrutist sisestada? (jah/ei): ").lower()

print("Programm lõpetab töö.")
