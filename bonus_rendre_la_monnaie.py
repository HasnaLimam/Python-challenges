## bonus_rendre_la_monnaie.py

montant = int(input("Monnaie à rendre : "))

billet_50 = montant // 50
reste = montant % 50

billet_20 = reste // 20
reste = reste % 20

piece_10 = reste // 10
reste = reste % 10

piece_5 = reste // 5
reste = reste % 5

piece_2 = reste // 2
reste = reste % 2

piece_1 = reste // 1

#  Affichage des résultat
print("Billets de 50 :", billet_50)
print("Billets de 20 :", billet_20)
print("Pièces de 10 :", piece_10)
print("Pièces de 5 :", piece_5)
print("Pièces de 2 :", piece_2)
print("Pièces de 1 :", piece_1)
