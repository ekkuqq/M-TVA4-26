
# Riietuse nõuandja
# Programm küsib kasutaja nime, temperatuuri, vihma ja tuule kiirust.
# Seejärel soovitab programm, mida selga panna.

nimi = input("Sisesta oma nimi: ").strip()

if not nimi.isalpha():
    print("Nimi peab olema ainult tähtedest!")
    nimi = "sõber"

nimi = nimi.capitalize()

try:
    temp = int(input("Mitu kraadi on õues? "))
except ValueError:
    print("Temperatuur peab olema arv! Võtan 0 kraadi.")
    temp = 0

vihm = input("Kas sajab vihma? (jah/ei) ").strip().lower()

try:
    tuul = float(input("Kui tugev on tuul (m/s)? "))
except ValueError:
    print("Tuule kiirus peab olema arv! Võtan 0 m/s.")
    tuul = 0

if temp < -10:
    riided = "talvejope, müts ja kindad"
elif temp < 5:
    riided = "soe jope ja müts"
elif temp < 15:
    riided = "kerge jope"
else:
    riided = "T-särk"

if vihm == "jah":
    riided += " ja vihmavari"

if tuul > 10:
    riided += " ja tuulekindel jope"

print(f"{nimi}, õues on {temp} kraadi. Pane selga: {riided}.")

if temp >= 25 and vihm != "jah":
    print("Ära unusta päikesekreemi!")
elif temp <= -20:
    print("Väga külm! Mõtle, kas pead üldse välja minema.")
