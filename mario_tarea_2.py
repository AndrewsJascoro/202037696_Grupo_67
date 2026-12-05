"""Módulo Tarea 2 - Escenario 4: Control de Flujo en Destiladora de Bioetanol."""

import random

MAX_ITERACIONES = 50


def ejecutar_tarea_2_destiladora() -> None:
    """Simula el control de caudal en la destiladora de bioetanol."""
    for ciclo in range(MAX_ITERACIONES):
        caudal = round(random.uniform(5.0, 30.0), 2)
        print(f"Iteración {ciclo + 1}")
        print(f"Caudal inicial: {caudal:.2f} L/min")

        if caudal > 25:
            print("VALIDACIÓN: Lote descartado por turbulencia")
            print("ALERTA: Proceso detenido por seguridad")
            break

        if caudal < 12:
            print("AJUSTE: Abriendo electroválvula de entrada")
            caudal += 1.5
        elif 12 <= caudal <= 18:
            print("ESTADO: Caudal de destilación en zona óptima")
        else:
            print("AJUSTE: Cerrando parcialmente la compuerta")
            caudal -= 2.0

        print(f"Caudal final: {caudal:.2f} L/min")
        print("-" * 45)
    else:
        print("CONTROL FINALIZADO")
        print("Se alcanzó el máximo de 50 iteraciones.")


if __name__ == "__main__":
    ejecutar_tarea_2_destiladora()