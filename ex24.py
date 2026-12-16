def llegir_llista():
    llista = []
    while True:
        try:
            num = int(input("Introdueix un número (o -1 per acabar): "))
            if num == -1:
                break
            llista.append(num)
        except ValueError:
            print("Si us plau, introdueix un número vàlid.")
    return llista
def crear_punts(llista):
    for num in llista:
        print('.' * num)


if __name__ == "__main__":
    llista = llegir_llista()
    crear_punts(llista)