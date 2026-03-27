import random


def solicitar_cantidad_dados() -> int:
    while True:
        try:
            cantidad = int(input("¿Cuántos dados quieres lanzar? (1-10): "))
            if 1 <= cantidad <= 10:
                return cantidad
            print("Debes ingresar un número entre 1 y 10.")
        except ValueError:
            print("Entrada inválida. Debes ingresar un número entero.")


def lanzar_dados(cantidad: int) -> list[int]:
    return [random.randint(1, 6) for _ in range(cantidad)]


def desea_jugar_otra_vez() -> bool:
    while True:
        respuesta = input("\n¿Quieres lanzar otra vez? (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        print("Entrada inválida. Escribe 's' para sí o 'n' para no.")


def main() -> None:
    print("=" * 40)
    print("         SIMULADOR DE DADOS")
    print("=" * 40)

    while True:
        cantidad = solicitar_cantidad_dados()
        resultados = lanzar_dados(cantidad)
        total = sum(resultados)

        print("\n--- RESULTADOS ---")
        for i, valor in enumerate(resultados, start=1):
            print(f"Dado {i}: {valor}")
        print(f"Total: {total}")

        if not desea_jugar_otra_vez():
            break

    print("\nGracias por usar este proyecto.")
    print("Portfolio: https://dax-adorno.github.io/")


if __name__ == "__main__":
    main()