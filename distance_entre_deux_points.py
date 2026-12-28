## Calcul d'une distance  {}
import math 
x1 = float(input("Entrer x1 de votre maison: "))
y1 = float(input("Entrer y1 de votre maison: "))
x2 = float(input("Entrer x2 du hanout: "))
y2 = float(input("Entrer y2 du hanout: "))

d = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print("La distance entre la maison et le hanout est: " , d)