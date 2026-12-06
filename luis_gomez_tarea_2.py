"""Módulo Tarea 2 - Control Térmico con Histéresis en Caldera."""

import random

SETPOINT_MIN = 78.0
SETPOINT_MAX = 92.0
LIMITE_CRITICO = 115.0
MUESTRAS_TOTALES = 30


def ejecutar_tarea_2_caldera() -> None:
    """Ejecuta lazo de control térmico con promedio móvil e histéresis."""
    historial_temp: list[float] = []
    acciones_control = 0

    for muestra in range(1, MUESTRAS_TOTALES + 1):
        lectura_sensor = round(random.uniform(55.0, 122.0), 2)
        historial_temp.append(lectura_sensor)
        promedio_actual = round(
            sum(historial_temp) / len(historial_temp), 2
        )

        print(f"Muestra {muestra:02d} | Sensor: {lectura_sensor} °C "
              f"| Promedio: {promedio_actual} °C")

        if lectura_sensor >= LIMITE_CRITICO:
            print("PARO DE EMERGENCIA: Temperatura excede límite seguro.")
            break

        if lectura_sensor < SETPOINT_MIN:
            acciones_control += 1
            potencia_quemador = round((SETPOINT_MIN - lectura_sensor) * 2.5, 1)
            print(f"ACCION: Quemador al {min(potencia_quemador, 100.0)}%")
        elif lectura_sensor > SETPOINT_MAX:
            acciones_control += 1
            print("ACCION: Válvula de vapor abierta para disipar calor.")
        else:
            print("ESTABLE: Caldera operando dentro de banda muerta.")

        print("-" * 55)
    else:
        print(f"CICLO COMPLETADO | Ajustes realizados: {acciones_control}")


if __name__ == "__main__":
    ejecutar_tarea_2_caldera()

