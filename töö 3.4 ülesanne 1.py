
# Ülesanne 1 - Kuused

n = int(input("Sisesta kuuskede arv (1-9): "))

# Kontrollime, et sisendiarv oleks vahemikus 1 kuni 9
while n < 1 or n > 9:
    n = int(input("Sisesta arv uuesti (1-9): "))

# Kuuse kuju loomine nelja reaga
kuusk = [
    "   /V\\",
    "  / V \\",
    " / V V \\",
    "/VV V VV\\"
]

# Prindin kuuse kuju n korda
for rida in kuusk:

    # Prindin iga kuuse rida n korda
    for i in range(n):
        print(rida, end=" ")
    print()
