"""Módulo Tarea 2 - Control Térmico en Caldera Industrial."""

import random

MAX_ITERACIONES = 50


def ejecutar_tarea_2_caldera() -> None:
    """Simula el control de temperatura en una caldera industrial."""
    for ciclo in range(MAX_ITERACIONES):
        temperatura = round(random.uniform(40.0, 130.0), 2)
        print(f"Iteración {ciclo + 1}")
        print(f"Temperatura inicial: {temperatura:.2f} °C")

        if temperatura > 115.0:
            print("VALIDACIÓN: Sobrecalentamiento crítico detectado")
            print("ALERTA: Quemador apagado y válvula de alivio abierta")
            break

        if temperatura < 75.0:
            print("AJUSTE: Encendiendo quemador auxiliar de gas")
            temperatura += 8.5
        elif 75.0 <= temperatura <= 95.0:
            print("ESTADO: Temperatura de operación en zona óptima")
        else:
            print("AJUSTE: Activando ventilación de enfriamiento")
            temperatura -= 6.0

        print(f"Temperatura final: {temperatura:.2f} °C")
        print("-" * 45)
    else:
        print("CONTROL FINALIZADO")
        print("Se alcanzó el máximo de 50 iteraciones.")


if __name__ == "__main__":
    ejecutar_tarea_2_caldera()
