# Sistema Médico "experto" con captura de datos y diagnóstico doble
def diagnostico_doble(fiebre, dolor_cabeza, tos, fatiga):
    puntuacion = 0
    if fiebre > 38: puntuacion += 3
    if dolor_cabeza: puntuacion += 2
    if tos: puntuacion += 2
    if fatiga: puntuacion += 1

    if puntuacion >= 6:
        return ("Diagnóstico principal: Probable gripe", "Diagnóstico alternativo: Posible resfriado")
    elif puntuacion >= 3:
        return ("Diagnóstico principal: Posible resfriado", "Diagnóstico alternativo: Síntomas leves")
    else:
        return ("Diagnóstico principal: Síntomas leves", "Diagnóstico alternativo: Sin signos de enfermedad significativa")

# Captura de datos desde el usuario
def capturar_datos():
    try:
        fiebre = float(input("Ingrese la temperatura corporal en °C: "))
        dolor_cabeza = input("¿Tiene dolor de cabeza? (s/n): ").strip().lower() == 's'
        tos = input("¿Tiene tos? (s/n): ").strip().lower() == 's'
        fatiga = input("¿Siente fatiga? (s/n): ").strip().lower() == 's'

        resultado = diagnostico_doble(fiebre, dolor_cabeza, tos, fatiga)
        print("\nResultados del diagnóstico:")
        print(resultado[0])
        print(resultado[1])
    except ValueError:
        print("Por favor, ingrese valores válidos.")

# Ejecutar el sistema
capturar_datos()