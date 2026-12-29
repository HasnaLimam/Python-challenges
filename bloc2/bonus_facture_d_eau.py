## FACTURE D EAU 
volume = float(input("entrer le volume d'eau  utilisé :"))
if volume <= 0:
   print("Invalide.Réesayer")
elif volume <= 6:
    prix = volume * 2
elif volume > 6 and volume <= 20 :   ## les 14 litres suivants 
    prix = volume * 5
else :  ## le reste 
    prix = volume * 8

print ("Volume en m³ : " , volume )
print ("le prix à payer est :  " , prix , "DH" )
