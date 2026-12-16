def taula_multiplicar(num):
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")

if __name__ == "__main__":
    while True:
        try:
            num = int(input("Introdueix un número (mínim 1 i màxim 20): "))
            if 1 <= num <= 20:
                taula_multiplicar(num)
                break
            else:
                print("Número fora de rang. Torna-ho a intentar.")
        except ValueError:
            print("Entrada no vàlida. Torna-ho a intentar.")