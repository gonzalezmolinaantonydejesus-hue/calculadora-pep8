"""Calculadora básica que cumple con normas de PEP8."""


def sumar(a, b):
    """Suma dos números."""
    return a + b


def restar(a, b):
    """Resta dos números."""
    return a - b


def multiplicar(a, b):
    """Multiplica dos números."""
    return a * b


def dividir(a, b):
    """Divide dos números. Lanza error si b es cero."""
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b


def main():
    """Menú principal de la calculadora."""
    print("1. Sumar\n2. Resta\n3. Multiplicar\n4. Dividir")
    opcion = input("Elige opción: ")

    a = float(input("Primer número: "))
    b = float(input("Segundo número: "))

    if opcion == "1":
        print("Resultado:", sumar(a, b))
    elif opcion == "2":
        print("Resultado:", restar(a, b))
    elif opcion == "3":
        print("Resultado:", multiplicar(a, b))
    elif opcion == "4":
        try:
            print("Resultado:", dividir(a, b))
        except ValueError as error:
            print("Error:", error)
    else:
        print("Opción inválida")


if __name__ == "__main__":
    main()
