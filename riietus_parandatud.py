
# Riietuse nõuandja
# Programm küsib kasutaja nime, välistemperatuuri ja seda, kas sajab vihma.
# Seejärel soovitab programm, mida selga panna.

nimi = input("Sisesta oma nimi: ").strip()

if not nimi.isalpha():  # parandatud: lisatud puuduv koolon
    print("Nimi peab olema ainult tähtedest!")
    nimi = "sõber"

nimi = nimi.capitalize()  # parandatud: salvestame muudetud nime muutujasse

try:
    temp = int(input("Mitu kraadi on õues? "))
except ValueError:
    print("Temperatuur peab olema arv! Võtan 0 kraadi.")
    temp = 0

vihm = input("Kas sajab vihma? (jah/ei) ").strip().lower()  # parandatud: lisatud lower(), et vastus oleks väiketähtedega

if temp < -10:  # parandatud: tingimused õiges järjekorras
    riided = "talvejope, müts ja kindad"
elif temp < 5:
    riided = "soe jope ja müts"
elif temp < 15:  # parandatud: else if asemel peab olema elif
    riided = "kerge jope"
else:
    riided = "T-särk"

if vihm == "jah":  # parandatud: võrdlemiseks kasutame ==, mitte =
    riided += " ja vihmavari"  # parandatud: lisame vihmavarju olemasolevale riietusele

print(f"{nimi}, õues on {temp} kraadi. Pane selga: {riided}.")  # parandatud: lisatud f-string

if temp >= 25 and vihm != "jah":  # parandatud: kasutame and, et päikesekreemi soovitada kuuma ja vihmavaba ilmaga
    print("Ära unusta päikesekreemi!")
elif temp <= -20:
    print("Väga külm! Mõtle, kas pead üldse välja minema.")
