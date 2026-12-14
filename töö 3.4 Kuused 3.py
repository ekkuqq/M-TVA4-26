
# Ülesanne 3 - Juhuslike arvude genereerimine.

import random

# Genereerime juhusliku arvude koguse vahemikus 1 kuni 50.
N = random.randint(1, 50)

positiivseid = 0

print("Genereeritud arvude kogus:", N)
print("Juhuslikud arvud:")

# Genereerime N juhuslikku arvu vahemikus -100 kuni 100.
for i in range(N):
    arv = random.randint(-100, 100)
    print(arv, end=" ")

    # Kontrollime, kas arv on positiivne.
    if arv > 0:
        positiivseid += 1

print()

# Programm prindib positiivsete arvude koguse.
print("Positiivsete arvude kogus:", positiivseid)
