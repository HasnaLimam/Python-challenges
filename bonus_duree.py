## Bonus 
Duree = int(input("entrer une duree en secondes: "))
 
heures = Duree // 3600
Reste_des_secondes = Duree % 3600

minutes = Reste_des_secondes // 60
Reste_des_secondes = Reste_des_secondes % 60

print(f"La durée que vous avez entrée est : {heures} h {minutes} min {Reste_des_secondes} s")