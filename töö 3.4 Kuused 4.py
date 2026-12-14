
# Ülesanne Kuused 4 - Paaris- ja paaritute numbrite loendamine.

jätka = "jah"

while jätka == "jah":

    # Küsime kasutajalt sisendit (naturaalarvu).
    sisend = input("Sisesta naturaalarv: ")

    # Kontrollime, et sisestatud väärtus sisaldaks ainult numbreid ning mitte tähti.
    while not sisend.isdigit() or int(sisend) == 0:
        print("Vigane sisend! Palun sisesta naturaalarv.")
        sisend = input("Sisesta naturaalarv: ")

    paaris = 0  # Loendame paarisarvude numbreid.
    paaritu = 0  # Loendame paaritute arvude numbreid.

    # Vaatame iga numbrit sisestatud arvus eraldi.
    for number in sisend:
        number = int(number)

        # Kontrollime, kas number on paaris või paaritu.
        if number % 2 == 0:
            paaris += 1
        else:
            paaritu += 1

    # Väljastame tulemused.
    print("Paarisnumbreid:", paaris)
    print("Paarituid numbreid:", paaritu)

    # Küsime kasutajalt, kas ta soovib uut arvu sisestada.
    jätka = input("Kas soovite uut arvu sisestada? (jah/ei): ").lower()

    # Kontroll, et vastus oleks ainult jah või ei.
    while jätka != "jah" and jätka != "ei":
        print("Vigane sisend! Palun sisesta jah või ei.")
        jätka = input("Kas soovite uut arvu sisestada? (jah/ei): ").lower()

print("Programm lõpetab töö.")
