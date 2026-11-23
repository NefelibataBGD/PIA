
# ==================================================
# TAREA 1 - PROGRAMACIÓN EN PYTHON
# Problema 3: Trabajo con conjuntos
# ==================================================


# DEFINICIÓN DE LA FUNCIÓN

# La función recibe dos listas de números enteros.

def operaciones_conjuntos(lista1, lista2):

    # PASO 1: Convertimos las listas en conjuntos.
    # set() crea un conjunto y elimina automáticamente los duplicados.

    conjunto1 = set(lista1)
    conjunto2 = set(lista2)


    # PASO 2: Calculamos la intersección.
    # & devuelve los elementos que están presentes en ambos conjuntos.

    interseccion = conjunto1 & conjunto2


    # PASO 3: Calculamos la unión.
    # | devuelve todos los elementos de ambos conjuntos sin repetir.

    union = conjunto1 | conjunto2


    # PASO 4: Calculamos la diferencia simétrica.
    # ^ devuelve los elementos que están en uno u otro conjunto,
    # pero no en los dos al mismo tiempo.

    diferencia_simetrica = conjunto1 ^ conjunto2


    # PASO 5: Creamos un diccionario con los tres resultados.
    # Cada operación será una clave y su resultado será el valor.

    resultado = {
        "interseccion": interseccion,
        "union": union,
        "diferencia_simetrica": diferencia_simetrica
    }


    # Devolvemos el diccionario con los resultados.

    return resultado


# ==================================================
# PROGRAMA PRINCIPAL: COMPROBACIÓN DE LA FUNCIÓN
# ==================================================

# Creamos dos listas de ejemplo.
# Incluimos algunos números repetidos para comprobar que set() los elimina.

lista1 = [1, 2, 3, 4, 4, 5]
lista2 = [4, 5, 6, 7, 7, 8]


# Llamamos a la función y guardamos el diccionario resultante.

resultado = operaciones_conjuntos(lista1, lista2)


# Mostramos las operaciones realizadas.

print("OPERACIONES CON CONJUNTOS")
print("-------------------------")

print("Intersección:", resultado["interseccion"])
print("Unión:", resultado["union"])
print("Diferencia simétrica:", resultado["diferencia_simetrica"])
