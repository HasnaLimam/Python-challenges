## 1.Pour l’exemple du total, écris sur papier la valeur de n et de total à chaque tour, avant de lancer le code.
total = 0               ## on affecte à la variable total la valeur 0
for n in range(1, 4):  ## la boucle commence par 1 et fini à 3, car 4 n'est pas compris 
    total = total + n  ##à chaque tour la variable total prend la somme de sa dernière valeur et le nombre n 
    print("tour", n, "total", total)  ## à la fin , print pour afficher la valeur de total

## 2.Dans l’exemple du while, enlève n = n + 1. Que va-t-il se passer ? Essaie, puis arrête le programme avec Ctrl+C.
n = 1
while n <= 3:
    n = n + 1  ## c'est la condition d'arrét ,
print("n à la sortie :", n)  

## 3.De 1 à 10 : saute 4 avec continue et arrête-toi à 8 avec break. Écris ce qui va s’afficher avant de lancer.
for i in range (1,11):
    if i== 4 :
        continue
    if i== 8:
        break
    print (i)

##4 .Avec while True, demande un mot encore et encore, jusqu’à ce que l’on tape « stop ». Sors avec break.
while True :
    mot = input("entrer un mot:")
    if mot == "stop" :
        break