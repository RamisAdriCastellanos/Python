def sumar_digits(num):
    suma = 0
    while num > 0:
        digit = num % 10
        suma += digit
        num //= 10
    return suma

def check_parity(num):
    suma = sumar_digits(num)
    if suma % 2 == 0:
        return "parell"
    else:
        return "senar"

if __name__ == "__main__":
    while True:
        try:
            num = int(input("Introdueix un número: "))
            if num < 0:
                print("Si us plau, introdueix un número positiu.")
            else:
                resultat = check_parity(num)
                print(f"La suma dels dígits de {num} és {sumar_digits(num)}, que és {resultat}.")
                break
        except ValueError:
            print("Entrada no vàlida. Torna-ho a intentar.")