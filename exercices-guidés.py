## Quel est le type de 12, de "12" et de 12.5 ? Réponds d’abord, puis vérifie avec type().{}
A = 12
B = "12"
C = 12.5
print(type (A))
print(type (B))
print(type (C))
## Demande un nombre et affiche son double. Fais-le d’abord sans int(). Que se passe-t-il ?
##(sans int()il le considère comme str)
nomber = int(input("entrer un nombre : "))
double = nomber * 2

print("le double de ce nombre est: ",double)

## a vaut 1 et b vaut 2. Échange leurs valeurs. Explique d’abord à voix haute, puis écris le code.
a = 1 
b = 2
print("après le changement:")
##la variable c garde la valeur de a 
c = a 
a = b
b = c
print("a =", a)
print("b =", b)