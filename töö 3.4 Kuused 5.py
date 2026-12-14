
# Ülesanne Kuused 5 - Arvude summa vahemikus A kuni B.

jätka = "jah"

while jätka == "jah":

    # Küsime kasutajalt algarvu A.
    sisend_a = input("Sisesta algarv A: ")

    # Kontrollime, et sisestatud väärtus oleks täisarv, kui ei siis küsime uuesti.
    while not sisend_a.lstrip("-").isdigit():
        print("Vigane sisend! Palun sisesta täisarv.")
        sisend_a = input("Sisesta algarv A: ")

    A = int(sisend_a)

    # Küsime kasutajalt lõpparvu B.
    sisend_b = input("Sisesta lõpparv B: ")

    # Kontrollime, et sisestatud väärtus oleks täisarv, kui ei siis küsime uuesti.
    while not sisend_b.lstrip("-").isdigit():
        print("Vigane sisend! Palun sisesta täisarv.")
        sisend_b = input("Sisesta lõpparv B: ")

    B = int(sisend_b)

    summa = 0

    # Liidame kokku kõik arvud vahemikus A kuni B.
    for arv in range(A, B + 1):
        summa += arv

    # Prindime arvude summa vahemikus A kuni B.
    print("Arvude summa vahemikus", A, "kuni", B, "on:", summa)

    # Küsime kasutajalt, kas soovib uut arvutust teha.
    jätka = input("Kas soovite uut arvutust teha? (jah/ei): ").lower()

    # Kontrollime, et vastus oleks ainult jah või ei.
    while jätka != "jah" and jätka != "ei":
        print("Vigane sisend! Palun sisesta jah või ei.")
        jätka = input("Kas soovite uut arvutust teha? (jah/ei): ").lower()

print("Programm lõpetab töö.")
