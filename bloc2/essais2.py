## question 1 : Demande un nombre et dis s’il est pair ou impair, avec %. Essaie 0, 7 et -4.

number = int(input( "Entrer un nombre aléatoire: "))
reste = number % 2 
if reste != 0 :
        print ("le nombre que vous avez entrer est impair")
else : 
        print ("le nombre que vous avez entrer est pair")
        
## question 2 :Reprends le premier exemple avec 17, 18 et 19. Prévois la réponse avant de lancer.
## question 3:  Écris le test note >= 10 avant le test note >= 14. Que donne 16 ? Pourquoi ?
Note = float(input("entrer une note : "))
if Note >= 10 :
        print ("vous avez une note superiere à 10")
elif Note >= 14 :   ## ici il va tester la première condition , si il est vrai il ne va pas tester la deuxsième  
        print ("vous avez une note superiere à 14")     
else : 
       print ("Non admis")
       print (Note >= 10, Note >= 14)
## question 4 : Écris la condition « la note est entre 0 et 20 », puis la condition contraire.

resultat= float (input("entrer un resultat : "))
if (resultat >= 0 and resultat <= 20 ) :
     print ("Votre note est entre 0 et 20 ")   
else : 
    print ("invalide. ")