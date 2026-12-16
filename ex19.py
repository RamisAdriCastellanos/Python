
def sumar_llista(llista):
    suma = 0
    for n in llista:
        suma += n
    return suma

def multiplicar_llista(llista):
    producte = 1
    for n in llista:
        producte *= n
    return producte

le = llegir_llista()
suma = sumar_llista(le)
producte = multiplicar_llista(le)
print(f"La suma dels elements de la llista és: {suma}")
print(f"El producte dels elements de la llista és: {producte}") 