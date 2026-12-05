# ESCENARIO 4: Control de Flujo en Destiladora de Bioetanol

caudal = 10.0
MAX_ITERACIONES = 50

for ciclo in range(MAX_ITERACIONES):

    print(f"Iteración {ciclo + 1}")
    print(f"Caudal: {caudal:.2f} L/min")

    # Condición de seguridad
    if caudal > 25:
        print("VALIDACIÓN: Lote descartado por turbulencia")
        break

    # Control del caudal
    if caudal < 12:
        print("AJUSTE: Abriendo electroválvula de entrada")
        caudal += 1.5

    elif 12 <= caudal <= 18:
        print("ESTADO: Caudal de destilación en zona óptima")

    else:
        print("AJUSTE: Cerrando parcialmente la compuerta")
        caudal -= 2.0

    print("-" * 45)

else:
    print("CONTROL FINALIZADO")
    print("Se alcanzó el máximo de 50 iteraciones.")
    