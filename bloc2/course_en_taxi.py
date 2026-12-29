## Course en taxi

Prix_au_compteur = int(input( "Entrer le prix au compteur : "))
Heure = input( "entrer l'heure actuelle: ")     ## 08:25
prix_nuit = Prix_au_compteur * 1.5
Heure,minutes = Heure .split(":")
Heure = int (Heure)

if Heure <= 0 or Heure >= 23 :
   print ("invalide")
elif Heure >= 20 or Heure <= 6 :   
  print ("c'est la nuit.")
  print ("le prix à payer est: ", prix_nuit ,"DH" )
else : 
   print(" le prix à payer est : " , Prix_au_compteur ,"DH" )

   