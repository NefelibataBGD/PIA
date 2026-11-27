
# ==================================================
# TAREA 1 - PROGRAMACIÓN EN PYTHON
# Problema 1: Procesamiento de una lista de enteros
# ==================================================


# Definimos una función que recibe una lista de números
def procesar_lista(numeros):

    # PASO 1 y 2: Creamos un conjunto para guardar los números
    # válidos, sin negativos y sin duplicados
    numeros_validos = set()

    # Recorremos todos los elementos de la lista original
    for numero in numeros:

        # Comprobamos que el número no sea negativo
        if numero >= 0:

            # Añadimos el número al conjunto.
            # Si ya existe, no se duplica.
            numeros_validos.add(numero)

    # PASO 3: Ordenamos los números de menor a mayor
    resultado = sorted(numeros_validos)

    # Devolvemos la lista definitiva
    return resultado


# ==================================================
# PROGRAMA PRINCIPAL: comprobamos que la función funciona
# ==================================================

lista = [4, -1, 2, 4, 3, -5, 2]

resultado = procesar_lista(lista)

print("Lista original:", lista)
print("Lista procesada:", resultado)
