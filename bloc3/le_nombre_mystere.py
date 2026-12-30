## le nombre mystère 
count = 0
while True:
    N = int(input("entrer un nombre:"))
    count += 1
    if N == 37:
        break
    if N > 37:
        print("plus petit")
    else:
        print("plus grand")
print("Bravo, trouvé en", count, "essais")