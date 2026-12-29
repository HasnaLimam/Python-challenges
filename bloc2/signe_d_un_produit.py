## Signe d'un produit
 
N1 = int(input("Entrer le premier nombre: "))
N2 = int (input("Entrer le deuxsième nombre: "))

produit = N1 * N2

if  produit <= 0 :
    print("le produit est négatif ")
else :
    print("le produit est positif ")
    
#On peut utiliser une autre instruction 

# if (N1 <= 0 and N2<= 0 ) or ( N1 >= 0 and N2 >= 0):
#    print("le produit est positif ")
# else:
#    print("le produit est négatif ")