import random


def generar_codi():
    """Genera un codi secret de 4 xifres (0-9). Les xifres poden repetir-se."""
    return [random.randint(0, 9) for _ in range(4)]


def demanar_codi():
    """Demana a l'usuari un codi de 4 xifres i el valida."""
    while True:
        entrada = input("Introdueix un codi de 4 xifres: ").strip()
        if len(entrada) == 4 and entrada.isdigit():
            return [int(c) for c in entrada]
        print("Error: has d'introduir exactament 4 xifres (0-9).")


def avaluar(secret, intent):
    """
    Retorna (encerts, coincidencies):
      - encerts: xifres correctes en la posició correcta
      - coincidencies: xifres que hi són però en una altra posició
    """
    encerts = 0
    secret_restant = []
    intent_restant = []

    # Primer comptem els encerts exactes
    for s, i in zip(secret, intent):
        if s == i:
            encerts += 1
        else:
            secret_restant.append(s)
            intent_restant.append(i)

    # Després les coincidències (sense comptar dues vegades la mateixa xifra)
    coincidencies = 0
    for xifra in intent_restant:
        if xifra in secret_restant:
            coincidencies += 1
            secret_restant.remove(xifra)

    return encerts, coincidencies


def jugar():
    secret = generar_codi()
    intents = 0

    print("=== MASTERMIND ===")
    print("He pensat un codi de 4 xifres. Intenta endevinar-lo!")

    while True:
        intent = demanar_codi()
        intents += 1
        encerts, coincidencies = avaluar(secret, intent)

        if encerts == 4:
            print(f"Enhorabona! Has endevinat el codi en {intents} intents.")
            break
        else:
            print(f"Encerts: {encerts}, Coincidències: {coincidencies}")

