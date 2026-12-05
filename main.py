"""Archivo principal de integración del repositorio 202037696_Grupo_67."""

import runpy
from pathlib import Path

import javier_silva


RUTA_BASE = Path(__file__).resolve().parent

MODULOS = [
    javier_silva,
]

ARCHIVOS_MARIO = [
    "mario_tarea2.py",
    "mario_tarea3.py",
]


def ejecutar_programa_integrado() -> None:
    """Ejecuta las actividades de cada colaborador."""

    print("=" * 60)
    print("INICIO DEL SISTEMA INTEGRADO | 202037696_Grupo_67")
    print("=" * 60)

    # Ejecución de las actividades de Javier
    print("\n=== ACTIVIDADES DE JAVIER SILVA ===")

    for modulo in MODULOS:
        modulo.ejecutar_tarea_2_ina219()
        modulo.ejecutar_tarea_3_phocos()

        if hasattr(modulo, "ejecutar_tarea_4_frecuencia"):
            modulo.ejecutar_tarea_4_frecuencia()

    # Ejecución de las actividades de Mario
    print("\n=== ACTIVIDADES DE MARIO QUIÑONES ===")

    for archivo in ARCHIVOS_MARIO:
        print("\n" + "=" * 60)
        print(f"EJECUTANDO: {archivo}")
        print("=" * 60)

        ruta_archivo = RUTA_BASE / archivo

        if ruta_archivo.is_file():
            runpy.run_path(
                str(ruta_archivo),
                run_name="__main__"
            )
        else:
            print(f"ERROR: No se encontró el archivo {archivo}")

    print("\n" + "=" * 60)
    print("=== EJECUCIÓN DEL SISTEMA FINALIZADA ===")
    print("=" * 60)


if __name__ == "__main__":
    ejecutar_programa_integrado()
