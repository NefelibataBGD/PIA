# ==================================================
# TAREA 1 - PROGRAMACIÓN EN PYTHON
# Problema 1: Procesamiento de una lista de enteros
# ==================================================


# Definimos una función que recibe una lista de números
def procesar_lista(numeros):

    # PASO 1: Crear una lista vacía para guardar los números válidos
    numeros_validos = []

    # Recorremos todos los elementos de la lista original
    for numero in numeros:

        # Comprobamos que el número no sea negativo
        if numero >= 0:

            # PASO 2: Comprobamos que no esté ya en la lista
            if numero not in numeros_validos:

                # Si no está repetido, lo añadimos
                numeros_validos.append(numero)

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
