"""Archivo principal de integración del repositorio 202037696_Grupo_67."""

import javier_silva
import luis_gomez
import mario


MODULOS = {
    "Javier Silva": [
        javier_silva.ejecutar_tarea_2_ina219,
        javier_silva.ejecutar_tarea_3_phocos,
        javier_silva.ejecutar_tarea_4_frecuencia,
    ],
    "Mario Quiñones": [
        mario.ejecutar_tarea_2,
        mario.ejecutar_tarea_3,
    ],
    "Luis Carlos Gómez": [
        luis_gomez.ejecutar_tarea_2,
        luis_gomez.ejecutar_tarea_3,
    ],
}


def ejecutar_programa_integrado() -> None:
    """Ejecuta las actividades de todos los colaboradores."""

    print("=" * 60)
    print("INICIO DEL SISTEMA INTEGRADO | 202037696_Grupo_67")
    print("=" * 60)

    for colaborador, actividades in MODULOS.items():

        print("\n" + "=" * 60)
        print(f"MODULO: {colaborador.upper()}")
        print("=" * 60)

        for actividad in actividades:
            actividad()

        print(f"\nMODULO FINALIZADO: {colaborador}")

    print("\n" + "=" * 60)
    print("EJECUCION FINALIZADA CORRECTAMENTE")
    print("=" * 60)


if __name__ == "__main__":
    ejecutar_programa_integrado()
