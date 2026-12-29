
# Signe de 3 nombres 
a = float(input("Entrer le premier nombre : "))
b = float(input("Entrer le deuxième nombre : "))
c = float(input("Entrer le troisième nombre : "))

compteur = 0

if a < 0:
    compteur += 1
if b < 0:
    compteur += 1
if c < 0:
    compteur += 1

# Déterminer le signe du produit 
if a == 0 or b == 0 or c == 0:
    print("nul")

elif compteur % 2 == 0:
    print("positif")

else:
    print("négatif")
