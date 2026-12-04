"""Archivo principal de integración del repositorio 202037696_Grupo_67."""

import javier_silva


MODULOS = [
    javier_silva,
]


def ejecutar_programa_integrado() -> None:
    """Ejecuta de forma sistemática las actividades de cada colaborador."""
    print("=== INICIO DEL SISTEMA INTEGRADO | 202037696_Grupo_67 ===")
    for modulo in MODULOS:
        modulo.ejecutar_tarea_2_ina219()
        modulo.ejecutar_tarea_3_phocos()
        if hasattr(modulo, "ejecutar_tarea_4_frecuencia"):
            modulo.ejecutar_tarea_4_frecuencia()
    print("\n=== EJECUCIÓN FINALIZADA CORRECTAMENTE ===")


if __name__ == "__main__":
    ejecutar_programa_integrado()