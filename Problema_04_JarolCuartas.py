# -*- coding: utf-8 -*-
# ------------------------------------------------------------
# Nombre del estudiante: Jarol Yesith Cuartas Molina
# Grupo: 213022_279
# Programa: Ingeniería de Telecomunicaciones
# Código Fuente: Anexo 4 - Banco de problemas - Fase 5, Problema 4
# ------------------------------------------------------------
# Fase 5 - Evaluación Final POA - Problema 4 (videoteca digital)
"""
Problema 4 - Títulos populares y recientes de una videoteca digital.

Curso: Fundamentos de Programación (213022) - UNAD
Fase 5 - Evaluación Final POA

Cada fila de la matriz es un título del catálogo:
[Título, Año de lanzamiento, Calificación (1 a 10), Género].
El programa cuenta cuántos títulos cumplen al mismo tiempo dos criterios:
calificación mayor o igual a un umbral y año de lanzamiento mayor o igual
a un año límite. Primero usa los criterios definidos en las constantes y
luego deja que el usuario pruebe otros criterios.
"""

# Matriz del catálogo:
# Columna 0: Título
# Columna 1: Año de lanzamiento
# Columna 2: Calificación (1 a 10)
# Columna 3: Género
CATALOGO = [
    ["Ecos del Pacífico", 2019, 8.7, "Drama"],
    ["La ruta del cóndor", 2012, 9.1, "Aventura"],
    ["Señal perdida", 2021, 7.4, "Ciencia ficción"],
    ["Mi abuelo el inventor", 2016, 8.0, "Comedia"],
    ["Noches en Bogotá", 2014, 8.5, "Romance"],
    ["Circuito cerrado", 2023, 9.3, "Suspenso"],
    ["El último bus", 2015, 8.4, "Terror"],
    ["Radio del recuerdo", 2010, 6.5, "Musical"],
    ["Frecuencia 279", 2020, 8.2, "Documental"],
]

INDICE_TITULO = 0
INDICE_ANIO = 1
INDICE_CALIFICACION = 2
INDICE_GENERO = 3

# Criterios definidos para la consulta principal.
UMBRAL_CALIFICACION = 8.0
ANIO_LIMITE = 2015

# Rangos válidos para los datos que escribe el usuario.
CALIFICACION_MINIMA = 1
CALIFICACION_MAXIMA = 10
ANIO_MINIMO = 1900
ANIO_MAXIMO = 2026


def cumple_criterios(titulo, umbral, anio_limite):
    """Indica si un título cumple los dos criterios al mismo tiempo.

    Parámetros:
        titulo (list): fila de la matriz [título, año, calificación, género].
        umbral (float): calificación mínima aceptada.
        anio_limite (int): año de lanzamiento mínimo aceptado.

    Retorna:
        bool: True si la calificación >= umbral y el año >= año límite.
    """
    calificacion_ok = titulo[INDICE_CALIFICACION] >= umbral
    anio_ok = titulo[INDICE_ANIO] >= anio_limite
    return calificacion_ok and anio_ok


def contar_titulos(matriz, umbral, anio_limite):
    """Cuenta los títulos de la matriz que cumplen ambos criterios.

    Parámetros:
        matriz (list): catálogo de títulos.
        umbral (float): calificación mínima aceptada.
        anio_limite (int): año de lanzamiento mínimo aceptado.

    Retorna:
        int: cantidad de títulos que cumplen los dos criterios.
    """
    contador = 0
    for titulo in matriz:
        if cumple_criterios(titulo, umbral, anio_limite):
            contador += 1
    return contador


def mostrar_catalogo(matriz, umbral, anio_limite):
    """Imprime el catálogo y marca qué títulos cumplen los criterios.

    Parámetros:
        matriz (list): catálogo de títulos.
        umbral (float): calificación mínima aceptada.
        anio_limite (int): año de lanzamiento mínimo aceptado.
    """
    print("\n" + "=" * 72)
    print(f"CATÁLOGO DE LA VIDEOTECA  (calificación >= {umbral}, "
          f"año >= {anio_limite})")
    print("=" * 72)
    print(f"{'#':<3}{'Título':<24}{'Año':>6}{'Calif.':>8}  "
          f"{'Género':<17}{'¿Cumple?':<8}")
    print("-" * 72)

    numero = 1
    for titulo in matriz:
        if cumple_criterios(titulo, umbral, anio_limite):
            resultado = "Sí"
        else:
            resultado = "No"
        print(f"{numero:<3}{titulo[INDICE_TITULO]:<24}"
              f"{titulo[INDICE_ANIO]:>6}{titulo[INDICE_CALIFICACION]:>8.1f}  "
              f"{titulo[INDICE_GENERO]:<17}{resultado:<8}")
        numero += 1
    print("-" * 72)


def mostrar_total(matriz, umbral, anio_limite):
    """Calcula y muestra el número total de títulos que cumplen.

    Parámetros:
        matriz (list): catálogo de títulos.
        umbral (float): calificación mínima aceptada.
        anio_limite (int): año de lanzamiento mínimo aceptado.
    """
    total = contar_titulos(matriz, umbral, anio_limite)
    print(f"Total de títulos que cumplen ambos criterios: "
          f"{total} de {len(matriz)}")


def leer_calificacion(mensaje):
    """Pide una calificación hasta que sea un número entre 1 y 10.

    Acepta coma o punto como separador decimal (8,5 o 8.5).

    Parámetros:
        mensaje (str): texto que se muestra al usuario.

    Retorna:
        float: calificación válida.
    """
    while True:
        texto = input(mensaje).strip().replace(",", ".")
        try:
            valor = float(texto)
        except ValueError:
            print("Dato no válido: escriba un número, por ejemplo 8 u 8.5.")
            continue
        if CALIFICACION_MINIMA <= valor <= CALIFICACION_MAXIMA:
            return valor
        print(f"La calificación debe estar entre {CALIFICACION_MINIMA} "
              f"y {CALIFICACION_MAXIMA}.")


def leer_anio(mensaje):
    """Pide un año hasta que sea un entero dentro del rango permitido.

    Parámetros:
        mensaje (str): texto que se muestra al usuario.

    Retorna:
        int: año válido.
    """
    while True:
        texto = input(mensaje).strip()
        try:
            valor = int(texto)
        except ValueError:
            print("Dato no válido: escriba el año con números, por ejemplo 2018.")
            continue
        if ANIO_MINIMO <= valor <= ANIO_MAXIMO:
            return valor
        print(f"El año debe estar entre {ANIO_MINIMO} y {ANIO_MAXIMO}.")


def main():
    """Ejecuta la consulta principal y luego las consultas del usuario."""
    print("Videoteca digital - Títulos populares y recientes")

    # Consulta principal con los criterios definidos en las constantes.
    mostrar_catalogo(CATALOGO, UMBRAL_CALIFICACION, ANIO_LIMITE)
    mostrar_total(CATALOGO, UMBRAL_CALIFICACION, ANIO_LIMITE)

    # Consultas adicionales con criterios escritos por el usuario.
    respuesta = input("\n¿Desea consultar con otros criterios? (s/n): ")
    respuesta = respuesta.strip().lower()
    while respuesta == "s":
        umbral = leer_calificacion("Calificación mínima (1 a 10): ")
        anio_limite = leer_anio(f"Año límite ({ANIO_MINIMO} a {ANIO_MAXIMO}): ")
        mostrar_catalogo(CATALOGO, umbral, anio_limite)
        mostrar_total(CATALOGO, umbral, anio_limite)
        respuesta = input("\n¿Desea consultar con otros criterios? (s/n): ")
        respuesta = respuesta.strip().lower()

    print("Programa finalizado.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nPrograma finalizado.")
