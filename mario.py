"""Módulo de integración de las actividades de Mario Quiñones."""

import runpy
from pathlib import Path


RUTA_BASE = Path(__file__).resolve().parent


def ejecutar_tarea_2() -> None:
    """Ejecuta la actividad correspondiente a la tarea 2."""
    print("\n--- Mario Quiñones | Tarea 2 ---")

    runpy.run_path(
        str(RUTA_BASE / "mario_tarea_2.py"),
        run_name="__main__"
    )


def ejecutar_tarea_3() -> None:
    """Ejecuta la actividad correspondiente a la tarea 3."""
    print("\n--- Mario Quiñones | Tarea 3 ---")

    runpy.run_path(
        str(RUTA_BASE / "mario_tarea_3.py"),
        run_name="__main__"
    )


def ejecutar_actividades() -> None:
    """Ejecuta todas las actividades del colaborador."""
    ejecutar_tarea_2()
    ejecutar_tarea_3()


if __name__ == "__main__":
    ejecutar_actividades()
