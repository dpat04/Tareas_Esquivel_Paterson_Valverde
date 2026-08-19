"""
Solucion de la Tarea 1.

Este archivo implementa las funciones filtrar_vocales y
encontrar_extremos, junto con sus respectivas validaciones
y codigos de retorno.
"""

# Codigo de ejecucion exitosa.
EXITO = 0

# Codigos de error para filtrar_vocales.
ERROR_CADENA_NO_STRING = -100
ERROR_CADENA_NO_ALFABETICA = -200
ERROR_CADENA_VACIA = -300
ERROR_CADENA_MUY_LARGA = -400
ERROR_BANDERA_NO_BOOLEANA = -500

# Codigos de error para encontrar_extremos.
ERROR_NO_LISTA = -600
ERROR_ELEMENTO_NO_NUMERICO = -700
ERROR_LISTA_VACIA = -800
ERROR_LISTA_MUY_LARGA = -900


def filtrar_vocales(cadena, bandera):
    """
    Filtra las vocales o consonantes presentes en una cadena.

    Parametros:
        cadena: Texto que se desea filtrar.
        bandera: Si es True retorna las vocales; si es False,
                 retorna las consonantes.

    Retorna:
        Una tupla con el codigo de estado y el texto filtrado.
        En caso de error, retorna el codigo de error y None.
    """

    # Verifica que cadena sea de tipo string.
    if not isinstance(cadena, str):
        return ERROR_CADENA_NO_STRING, None

    # Verifica que la cadena no este vacia.
    if cadena == "":
        return ERROR_CADENA_VACIA, None

    # Verifica que la cadena contenga solamente letras.
    if not cadena.isalpha():
        return ERROR_CADENA_NO_ALFABETICA, None

    # Verifica que la cadena no supere los 30 caracteres.
    if len(cadena) > 30:
        return ERROR_CADENA_MUY_LARGA, None

    # Verifica que bandera sea exclusivamente True o False.
    if not isinstance(bandera, bool):
        return ERROR_BANDERA_NO_BOOLEANA, None

    # Define todas las vocales permitidas.
    vocales = "aeiouAEIOU"

    # Almacena el resultado del filtrado.
    cadena_filtrada = ""

    # Recorre todos los caracteres respetando su orden.
    for caracter in cadena:
        if bandera and caracter in vocales:
            cadena_filtrada += caracter.lower()

        elif not bandera and caracter not in vocales:
            cadena_filtrada += caracter

    # Retorna codigo de exito y resultado.
    return EXITO, cadena_filtrada


def encontrar_extremos(lista_numeros):
    """
    Encuentra el valor minimo y maximo de una lista de numeros.

    Parametros:
        lista_numeros: Lista que contiene valores int o float.

    Retorna:
        Una tupla con codigo de estado, valor minimo y valor maximo.
        En caso de error, retorna codigo de error, None y None.
    """

    # Verifica que el parametro recibido sea una lista.
    if not isinstance(lista_numeros, list):
        return ERROR_NO_LISTA, None, None

    # Verifica que todos los elementos sean numeros.
    for numero in lista_numeros:
        if isinstance(numero, bool) or not isinstance(
            numero, (int, float)
        ):
            return ERROR_ELEMENTO_NO_NUMERICO, None, None

    # Verifica que la lista no este vacia.
    if len(lista_numeros) == 0:
        return ERROR_LISTA_VACIA, None, None

    # Verifica que la lista tenga como maximo 15 elementos.
    if len(lista_numeros) > 15:
        return ERROR_LISTA_MUY_LARGA, None, None

    # Obtiene el menor y el mayor valor.
    valor_minimo = min(lista_numeros)
    valor_maximo = max(lista_numeros)

    # Retorna codigo de exito, minimo y maximo.
    return EXITO, valor_minimo, valor_maximo
