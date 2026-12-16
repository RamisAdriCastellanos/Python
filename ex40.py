def demanar_numero(missatge, minim, maxim, tipus=float):
    """Demana un nombre a l'usuari fins que sigui vàlid i estigui dins del rang."""
    while True:
        try:
            valor = tipus(input(missatge))
        except ValueError:
            print("Error: has d'introduir un número vàlid.")
            continue
        if minim <= valor <= maxim:
            return valor
        print(f"Error: el valor ha d'estar entre {minim} i {maxim}.")


def main():
    c_inicial = demanar_numero("Quantitat a sol·licitar (50000 - 800000 €): ", 50000, 800000)
    interes = demanar_numero("Interès anual (0.5 - 13 %): ", 0.5, 13)
    anys = demanar_numero("Número d'anys (3 - 40): ", 3, 40, int)

    c_final = c_inicial * (1 + interes / 100) ** anys

    print("\n--- Resultat ---")
    print(f"Capital inicial: {c_inicial:,.2f} €")
    print(f"Interès:         {interes} %")
    print(f"Anys:            {anys}")
    print(f"Capital final:   {c_final:,.2f} €")


main()