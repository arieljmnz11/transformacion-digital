"""Script para generar una lista de números aleatorios y calcular su promedio."""

import random


def generar_numeros(tamano_lista: int) -> list[int]:
    """Genera una lista de números enteros aleatorios entre 0 y 1000.

    Args:
        tamano_lista: Cantidad de elementos a generar en la lista.

    Returns:
        Lista con los números enteros generados aleatoriamente.

    Raises:
        ValueError: Si el tamaño de la lista es negativo.
    """
    if tamano_lista < 0:
        raise ValueError("El tamaño de la lista no puede ser negativo.")
    return [random.randint(0, 1000) for _ in range(tamano_lista)]


def calcular_promedio(numeros: list[int | float]) -> float:
    """Calcula el promedio aritmético exacto de una lista de números.

    Args:
        numeros: Lista de valores numéricos a promediar.

    Returns:
        Promedio exacto de los valores en la lista.

    Raises:
        ValueError: Si la lista está vacía.
    """
    if not numeros:
        raise ValueError("No se puede calcular el promedio de una lista vacía.")
    return sum(numeros) / len(numeros)


def formatear_resultado(promedio: float) -> str:
    """Formatea el valor del promedio redondeado a dos decimales para mostrarlo.

    Args:
        promedio: Valor numérico exacto del promedio calculado.

    Returns:
        Cadena de texto con el promedio redondeado a dos decimales.
    """
    return f"El promedio calculado es {promedio:.2f}"


if __name__ == "__main__":
    tamano = int(input("Ingrese el tamaño de la lista a calcular su promedio: "))
    lista = generar_numeros(tamano)
    resultado = calcular_promedio(lista)
    print(formatear_resultado(resultado))
