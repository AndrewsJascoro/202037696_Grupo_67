python
"""Módulo integrador de las actividades de Luis Carlos Gómez."""

import luis_gomez_tarea_2
import luis_gomez_tarea_3


def ejecutar_tarea_2() -> None:
    """Ejecuta la actividad correspondiente a la Tarea 2."""
    print("\n--- Luis Carlos Gómez | Tarea 2 ---")
    luis_gomez_tarea_2.ejecutar_tarea_2_caldera()


def ejecutar_tarea_3() -> None:
    """Ejecuta la actividad correspondiente a la Tarea 3."""
    print("\n--- Luis Carlos Gómez | Tarea 3 ---")
    luis_gomez_tarea_3.ejecutar_tarea_3_max31865()


def ejecutar_actividades() -> None:
    """Ejecuta todas las actividades del colaborador."""
    ejecutar_tarea_2()
    ejecutar_tarea_3()


if __name__ == "__main__":
    ejecutar_actividades()
