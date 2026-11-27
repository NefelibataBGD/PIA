
# ==================================================
# TAREA 1 - PROGRAMACIÓN EN PYTHON
# Problema 2: Frecuencia de palabras en un texto
# ==================================================

# IMPORTACIÓN DE MÓDULOS

# Importamos el módulo string, que contiene herramientas para
# trabajar con cadenas de texto. Lo utilizaremos para obtener
# los signos de puntuación habituales.
import string


# ==================================================
# DEFINICIÓN DE LA FUNCIÓN
# ==================================================

# La función recibe dos parámetros:
# - lista_palabras: palabras cuya frecuencia queremos calcular.
# - ruta_fichero: ubicación del archivo de texto que vamos a leer.

def contar_palabras(lista_palabras, ruta_fichero):

    # PASO 1: LEER EL FICHERO

    # with permite abrir un fichero y cerrarlo automáticamente
    # cuando terminamos de trabajar con él.
    # open() abre el fichero en modo lectura ("r").
    # as fichero guarda el fichero abierto en esta variable.
    # encoding="utf-8" permite leer correctamente tildes y caracteres especiales.

    # try permite controlar posibles errores al abrir el fichero.
    try:
        with open(ruta_fichero, "r", encoding="utf-8") as fichero:

            # read() lee todo el contenido del fichero y lo guarda en texto.
            texto = fichero.read()

    # Si el fichero no existe o la ruta es incorrecta, mostramos un mensaje
    # y devolvemos None para evitar que el programa falle.
    except FileNotFoundError:
        print("Error: no se ha encontrado el fichero:", ruta_fichero)
        return None


    # PASO 2: NORMALIZAR EL TEXTO

    # lower() convierte todas las letras a minúsculas.
    # Así evitamos diferencias entre "Python" y "python".

    texto = texto.lower()

    # Eliminamos los signos de puntuación.
    # string.punctuation contiene los signos de puntuación habituales.
    # Añadimos también los signos de apertura españoles ¿ y ¡.

    signos = string.punctuation + "¡¿"

    # maketrans() crea una tabla de traducción.
    # Sus dos primeros argumentos están vacíos porque no queremos
    # sustituir caracteres por otros.
    # El tercer argumento indica qué caracteres queremos eliminar.
    #
    # translate() aplica esa tabla al texto y elimina los signos indicados.

    texto = texto.translate(str.maketrans("", "", signos))


    # PASO 3: SEPARAR EL TEXTO EN PALABRAS

    # split() divide el texto en una lista de palabras.
    # Utiliza los espacios en blanco como separadores.

    palabras_texto = texto.split()


    # PASO 4: CREAR EL DICCIONARIO DE FRECUENCIAS

    # Creamos un diccionario vacío.
    # Las claves serán las palabras y los valores sus frecuencias.

    frecuencias = {}

    # Recorremos la lista de palabras que queremos buscar.

    for palabra in lista_palabras:

        # Convertimos cada palabra a minúsculas para que coincida
        # con el formato del texto que hemos normalizado.
        palabra = palabra.lower()

        # Eliminamos también los signos de puntuación de las palabras
        # de búsqueda, utilizando la misma tabla de traducción.
        palabra = palabra.translate(str.maketrans("", "", signos))

        # Añadimos cada palabra como clave del diccionario
        # y le asignamos inicialmente una frecuencia de 0.
        frecuencias[palabra] = 0


    # PASO 5: CONTAR LAS APARICIONES

    # Recorremos todas las palabras que hemos obtenido del fichero.

    for palabra in palabras_texto:

        # Comprobamos si la palabra está entre las claves del diccionario.
        if palabra in frecuencias:

            # Si existe, aumentamos su frecuencia en una unidad.
            # Es equivalente a: frecuencias[palabra] = frecuencias[palabra] + 1
            frecuencias[palabra] += 1


    # PASO 6: DEVOLVER LOS RESULTADOS

    # Ordenamos el diccionario alfabéticamente por sus claves.
    # items() obtiene los pares palabra-frecuencia.
    # sorted() ordena esos pares por la palabra.
    # dict() convierte el resultado ordenado nuevamente en un diccionario.

    return dict(sorted(frecuencias.items()))


# ==================================================
# PROGRAMA PRINCIPAL: COMPROBACIÓN DE LA FUNCIÓN
# ==================================================

# Lista de palabras cuya frecuencia queremos conocer.

palabras_buscar = [
    "Python",
    "programación",
    "datos",
    "aprendizaje",
    "inteligencia",
    "código",
    "práctica",
    "lenguaje",
    "aplicaciones",
    "tecnologías"
]


# Indicamos la ruta del fichero de texto.
# Como está en la misma carpeta que el programa, basta con su nombre.

ruta = "texto.txt"


# Llamamos a la función pasando la lista y la ruta del fichero.
# Guardamos el diccionario que devuelve en la variable resultado.

resultado = contar_palabras(palabras_buscar, ruta)


# ==================================================
# MOSTRAR LOS RESULTADOS
# ==================================================

print("FRECUENCIA DE PALABRAS")
print("----------------------")

# Comprobamos que la función ha devuelto un resultado.
if resultado is not None:

    # Recorremos el diccionario y mostramos cada palabra con su frecuencia.
    for palabra, frecuencia in resultado.items():
        print(palabra, ":", frecuencia)

        