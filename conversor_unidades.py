historial = []  # Lista global para guardar las conversiones realizadas


def convertir_longitud():
    print("\n--- Conversión de longitud ---")
    print("1) Metros a centímetros")
    print("2) Centímetros a metros")
    opcion = input("Elija una opción: ")

    if opcion == "1":
        try:
            metros = float(input("Ingrese la cantidad en metros: "))
            centimetros = metros * 100
            resultado = f"{metros} m → {centimetros} cm"
            historial.append(resultado)
            print(resultado + "\n")
        except ValueError:
            print("Por favor ingrese un número válido.\n")

    elif opcion == "2":
        try:
            centimetros = float(input("Ingrese la cantidad en centímetros: "))
            metros = centimetros / 100
            resultado = f"{centimetros} cm → {metros} m"
            historial.append(resultado)
            print(resultado + "\n")
        except ValueError:
            print("Por favor ingrese un número válido.\n")
    else:
        print("Opción no válida.\n")


def convertir_temperatura():
    print("\n--- Conversión de temperatura ---")
    print("1) Celsius a Fahrenheit")
    print("2) Fahrenheit a Celsius")
    opcion = input("Elija una opción: ")

    if opcion == "1":
        try:
            celsius = float(input("Ingrese la temperatura en °C: "))
            fahrenheit = celsius * 9 / 5 + 32
            resultado = f"{celsius} °C → {fahrenheit} °F"
            historial.append(resultado)
            print(resultado + "\n")
        except ValueError:
            print("Por favor ingrese un número válido.\n")

    elif opcion == "2":
        try:
            fahrenheit = float(input("Ingrese la temperatura en °F: "))
            celsius = (fahrenheit - 32) * 5 / 9
            resultado = f"{fahrenheit} °F → {celsius} °C"
            historial.append(resultado)
            print(resultado + "\n")
        except ValueError:
            print("Por favor ingrese un número válido.\n")
    else:
        print("Opción no válida.\n")


def convertir_masa():
    print("\n--- Conversión de masa ---")
    print("1) Kilogramos a libras")
    print("2) Libras a kilogramos")
    opcion = input("Elija una opción: ")

    if opcion == "1":
        try:
            kg = float(input("Ingrese la masa en kg: "))
            lb = kg * 2.20462
            resultado = f"{kg} kg → {lb} lb"
            historial.append(resultado)
            print(resultado + "\n")
        except ValueError:
            print("Por favor ingrese un número válido.\n")

    elif opcion == "2":
        try:
            lb = float(input("Ingrese la masa en lb: "))
            kg = lb / 2.20462
            resultado = f"{lb} lb → {kg} kg"
            historial.append(resultado)
            print(resultado + "\n")
        except ValueError:
            print("Por favor ingrese un número válido.\n")
    else:
        print("Opción no válida.\n")


def mostrar_menu():
    print("===== CONVERSOR DE UNIDADES =====")
    print("1) Longitud (m ↔ cm)")
    print("2) Temperatura (°C ↔ °F)")
    print("3) Masa (kg ↔ lb)")
    print("0) Salir")


def mostrar_historial():
    print("\n======= HISTORIAL DE CONVERSIONES =======")
    if not historial:
        print("No se realizaron conversiones.")
    else:
        for item in historial:
            print("- " + item)
    print("=========================================\n")


def main():
    while True:
        mostrar_menu()
        opcion = input("Elija una opción: ")

        if opcion == "1":
            convertir_longitud()
        elif opcion == "2":
            convertir_temperatura()
        elif opcion == "3":
            convertir_masa()
        elif opcion == "0":
            mostrar_historial()
            print("Saliendo del conversor. ¡Adiós!")
            break
        else:
            print("Opción no válida. Intente de nuevo.\n")


if __name__ == "__main__":
    main()
