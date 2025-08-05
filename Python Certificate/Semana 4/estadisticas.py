# estadisticas.py

import statistics

def calcular_media(lista):
    return statistics.mean(lista)

def calcular_mediana(lista):
    return statistics.median(lista)

def calcular_moda(lista):
    try:
        return statistics.mode(lista)
    except statistics.StatisticsError:
        return "No hay una única moda"

def calcular_desviacion_estandar(lista):
    return statistics.stdev(lista)

def resumen_estadistico(lista):
    return {
        "media": round(calcular_media(lista),2),
        "mediana": calcular_mediana(lista),
        "moda": calcular_moda(lista),
        "desviacion_estandar": round(calcular_desviacion_estandar(lista),2)
    }
