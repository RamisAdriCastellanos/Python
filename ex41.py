def main():
    num = int(input("Introdueix un número menor de 100: "))
    if num >= 100:
        print("El número ha de ser menor de 100.")
        return

    suma_quadrats = 0
    for i in range(num, 0, -4):
        suma_quadrats += i ** 2

    print(f"La suma dels quadrats dels números separats per quatre posicions és: {suma_quadrats}")