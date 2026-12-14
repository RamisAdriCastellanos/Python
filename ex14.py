def demana_numero(missatge):
    while True:
        try:
            return float(input(missatge))
        except ValueError:
            print("Error: has d'introduir un número vàlid.")


def format_resultat(n):
    # Mostra 5 en lloc de 5.0 si és un enter
    return int(n) if n == int(n) else n


def canvi_de_base():
    bases = {1: 2, 2: 8, 3: 10, 4: 16}

    print("Canvi de base:")
    print("1: Binari")
    print("2: Octal")
    print("3: Decimal")
    print("4: Hexadecimal")

    try:
        origen = int(input("Introdueix la base d'origen: "))
        desti = int(input("Introdueix la base de destí: "))
    except ValueError:
        print("Error: les bases han de ser números (1-4).")
        return

    if origen not in bases:
        print("Base d'origen no vàlida.")
        return
    if desti not in bases:
        print("Base de destí no vàlida.")
        return

    numero = input("Introdueix el número que vols convertir: ").strip()

    try:
        decimal = int(numero, bases[origen])
    except ValueError:
        print("Error: el número no és vàlid per a la base d'origen.")
        return

    if desti == 1:
        resultat = format(decimal, "b")
    elif desti == 2:
        resultat = format(decimal, "o")
    elif desti == 3:
        resultat = str(decimal)
    else:
        resultat = format(decimal, "X")

    print("El resultat de la conversió és:", resultat)


try:
    x = int(input("Quina operació vols fer? (1: suma, 2: resta, 3: multiplicació, 4: divisió, 5: canvi de base): "))
except ValueError:
    print("Error: has d'introduir un número de l'1 al 5.")
else:
    if x in (1, 2, 3, 4):
        a = demana_numero("Introdueix el primer número: ")
        b = demana_numero("Introdueix el segon número: ")

        if x == 1:
            print("El resultat de la suma és:", format_resultat(a + b))
        elif x == 2:
            print("El resultat de la resta és:", format_resultat(a - b))
        elif x == 3:
            print("El resultat de la multiplicació és:", format_resultat(a * b))
        else:
            if b != 0:
                print("El resultat de la divisió és:", format_resultat(a / b))
            else:
                print("Error: No es pot dividir per zero.")
    elif x == 5:
        canvi_de_base()
    else:
        print("Operació no vàlida.")

