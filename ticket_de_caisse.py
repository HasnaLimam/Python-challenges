## Ticket de caisse  {} 
Article = input("Entrez l'article que vous avez choisi: ")
Prix = int (input("Entrez son prix : "))
Quantité = int(input("Entrer la quantité de cet article: "))
Remise_en_porcentage = float(input("Entrez le remise en %: "))

Total = Prix * Quantité
remise = Total * Remise_en_porcentage / 100
Prix_à_payer = Total - remise

print(f"{Quantité} x {Article}")
print(f"Total   : {Total:.2f} DH")
print(f"Remise  : {remise:.2f} DH")
print(f"À payer : {Prix_à_payer:.2f} DH")
