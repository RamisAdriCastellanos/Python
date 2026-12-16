paraula1 = input("Introdueix la primera paraula: ").strip().lower()
paraula2 = input("Introdueix la segona paraula: ").strip().lower()

if len(paraula1) >= 3 and len(paraula2) >= 3 and paraula1[-3:] == paraula2[-3:]:
    print("Rimen")
elif len(paraula1) >= 2 and len(paraula2) >= 2 and paraula1[-2:] == paraula2[-2:]:
    print("Rimen un poc")
else:
    print("No rimen")