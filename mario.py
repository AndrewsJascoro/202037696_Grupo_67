"""Módulo integrador de las actividades de Mario Quiñones."""

import mario_tarea_2
import mario_tarea_3


def ejecutar_tarea_2() -> None:
    """Ejecuta la actividad correspondiente a la Tarea 2."""
    print("\n--- Mario Quiñones | Tarea 2 ---")
    mario_tarea_2.ejecutar_tarea_2_destiladora()


def ejecutar_tarea_3() -> None:
    """Ejecuta la actividad correspondiente a la Tarea 3."""
    print("\n--- Mario Quiñones | Tarea 3 ---")
    mario_tarea_3.ejecutar_tarea_3_bme680()


def ejecutar_actividades() -> None:
    """Ejecuta todas las actividades del colaborador."""
    ejecutar_tarea_2()
    ejecutar_tarea_3()


if __name__ == "__main__":
    ejecutar_actividades()