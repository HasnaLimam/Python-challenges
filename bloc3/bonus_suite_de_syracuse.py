n = int(input("entrer le nombre de départ : "))
depart = n          
etapes = 0
maximum = n

while n != 1:
    if n % 2 == 0:          # si n est pair
        n = n // 2
    else:                   # si n est impair
        n = n * 3 + 1
    
    etapes += 1
    if n > maximum:
        maximum = n

print(etapes, "étapes, maximum", maximum)