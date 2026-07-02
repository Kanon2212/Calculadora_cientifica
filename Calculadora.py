import math


def mostrar_menu():
    print("Calculadora científica")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Raíz cuadrada")
    print("7. Seno")
    print("8. Coseno")
    print("9. Tangente")
    print("10. Logaritmo natural")
    print("11. Logaritmo base 10")
    print("12. Exponencial")
    print("13. Salir")


def leer_numero(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Entrada inválida. Intenta de nuevo.")


def leer_angulo(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Entrada inválida. Intenta de nuevo.")


def main():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")

        if opcion == "1":
            a = leer_numero("Primer número: ")
            b = leer_numero("Segundo número: ")
            print(f"Resultado: {a + b}\n")
        elif opcion == "2":
            a = leer_numero("Primer número: ")
            b = leer_numero("Segundo número: ")
            print(f"Resultado: {a - b}\n")
        elif opcion == "3":
            a = leer_numero("Primer número: ")
            b = leer_numero("Segundo número: ")
            print(f"Resultado: {a * b}\n")
        elif opcion == "4":
            a = leer_numero("Primer número: ")
            b = leer_numero("Segundo número: ")
            if b == 0:
                print("Error: división entre cero no permitida.\n")
            else:
                print(f"Resultado: {a / b}\n")
        elif opcion == "5":
            a = leer_numero("Base: ")
            b = leer_numero("Exponente: ")
            print(f"Resultado: {math.pow(a, b)}\n")
        elif opcion == "6":
            a = leer_numero("Número: ")
            if a < 0:
                print("Error: no se puede calcular la raíz cuadrada de un número negativo.\n")
            else:
                print(f"Resultado: {math.sqrt(a)}\n")
        elif opcion == "7":
            grados = leer_angulo("Ángulo en grados: ")
            rad = math.radians(grados)
            print(f"Resultado: {math.sin(rad)}\n")
        elif opcion == "8":
            grados = leer_angulo("Ángulo en grados: ")
            rad = math.radians(grados)
            print(f"Resultado: {math.cos(rad)}\n")
        elif opcion == "9":
            grados = leer_angulo("Ángulo en grados: ")
            rad = math.radians(grados)
            print(f"Resultado: {math.tan(rad)}\n")
        elif opcion == "10":
            a = leer_numero("Número: ")
            if a <= 0:
                print("Error: el logaritmo natural solo está definido para números positivos.\n")
            else:
                print(f"Resultado: {math.log(a)}\n")
        elif opcion == "11":
            a = leer_numero("Número: ")
            if a <= 0:
                print("Error: el logaritmo base 10 solo está definido para números positivos.\n")
            else:
                print(f"Resultado: {math.log10(a)}\n")
        elif opcion == "12":
            a = leer_numero("Número: ")
            print(f"Resultado: {math.exp(a)}\n")
        elif opcion == "13":
            print("Saliendo...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.\n")


if __name__ == "__main__":
    main()
