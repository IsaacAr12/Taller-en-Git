def convertir_longitud():
    print("\n--- Conversión de longitud ---")
    print("1) Metros a centímetros")
    print("2) Centímetros a metros")
    opcion = input("Elija una opción: ")

    if opcion == "1":
        try:
            metros = float(input("Ingrese la cantidad en metros: "))
            centimetros = metros * 100
            print(f"{metros} m equivalen a {centimetros} cm\n")
        except ValueError:
            print("Por favor ingrese un número válido.\n")
    elif opcion == "2":
        try:
            centimetros = float(input("Ingrese la cantidad en centímetros: "))
            metros = centimetros / 100
            print(f"{centimetros} cm equivalen a {metros} m\n")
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
            print(f"{celsius} °C equivalen a {fahrenheit} °F\n")
        except ValueError:
            print("Por favor ingrese un número válido.\n")
    elif opcion == "2":
        try:
            fahrenheit = float(input("Ingrese la temperatura en °F: "))
            celsius = (fahrenheit - 32) * 5 / 9
            print(f"{fahrenheit} °F equivalen a {celsius} °C\n")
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
            print(f"{kg} kg equivalen a {lb} lb\n")
        except ValueError:
            print("Por favor ingrese un número válido.\n")
    elif opcion == "2":
        try:
            lb = float(input("Ingrese la masa en lb: "))
            kg = lb / 2.20462
            print(f"{lb} lb equivalen a {kg} kg\n")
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
            print("Saliendo del conversor. ¡Adiós!")
            break
        else:
            print("Opción no válida. Intente de nuevo.\n")


if __name__ == "__main__":
    main()
