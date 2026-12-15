# ruut, ristkülik ja ring ülesanne

import math # eemaldasin "from math import pi" ja kasutan math.pi, sest muidu on vale syntax
print("Ruudu karakteristikud")
a = float(input("Sisesta ruudu külje pikkus => ")) #lisasin float, et saaks arvutada ka komakohaga ning parandasin jutumärgid.

S=a**2
print("Ruudu pindala", S)

P=4*a
print("Ruudu ümbermõõt", P) # parandasin jutumärgid.

di=a*math.sqrt(2) #lisasin puuduva t tähe .sqrt() funktsioonile.
print("Ruudu diagonaal", round(di,2))
print()
print("Ristküliku karakteristikud") #eemaldasin üleliigse sulu.

b=float(input("Sisesta ristküliku 1. külje pikkus => ")) #lisasin float, et saaks arvutada ka komakohaga ning parandasin jutumärgid.
c=float(input("Sisesta ristküliku 2. külje pikkus => ")) #lisasin float, et saaks arvutada ka komakohaga ning parandasin jutumärgid.

S=b*c

print("Ristküliku pindala", S) #parandasin jutumärgid.

P=2*(b+c) #lisatud korrutusmärk ümbermõõdu valemile.
print("Ristküliku ümbermõõt", P)

di=math.sqrt(b**2+c**2) #parandasin asendamise kujul **2
print("Ristküliku diagonaal", round(di,2)) #lisasin puuduva sulgeva sulu.

print()

print("Ringi karakteristikud")

r=float(input("Sisesta ringi raadiuse pikkus => ")) #lisasin float, et saaks arvutada ka komakohaga, parandasin jutumärgid ja lisasin puuduva sulgeva sulu.

d=2*r #lisasin korrutusmärgi, et oleks korrektne matemaatiline avaldis.
print("Ringi läbimõõt", d)

S=math.pi*r**2 #eemaldasin sulud
print("Ringi pindala", round(S))

C=2*math.pi*r #lisasin korrektse math valemi
print("Ringjoone pikkus", round(C)) #lisasin sulgeva sule
