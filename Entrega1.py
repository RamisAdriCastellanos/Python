n = int(input("Introdueix un numero: "))

paraules = []
for i in range(n):
    paraula = input("Introdueix una paraula: ")
    paraules.append(paraula)


for paraula in paraules:
    longitud = len(paraula)
    print(f"La paraula '{paraula}' té una longitud de {longitud} caràcters.")


senars = 0
parells = 0

for paraula in paraules:
    longitud = len(paraula)
    if longitud % 2 == 0:
        parells += 1
    else:
        senars += 1

print(f"Hi ha {senars} paraules amb longitud senar i {parells} paraules amb longitud parell.")


a_words = []
for paraula in paraules:
    if 'a' in paraula:
        a_words.append(paraula)

print("Les paraules que contenen la vocal 'a' són:")
for paraula in a_words:
    print(f" - {paraula}")


repetides = []
for paraula in paraules:
    if paraules.count(paraula) > 1 and paraula not in repetides:
        repetides.append(paraula)

if repetides:
    print("Les paraules que es repeteixen són:")
    for paraula in repetides:
        print(f" - {paraula}")
else:
    print("No hi ha cap paraula que es repeteixi.")