"""Módulo de Javier Andrés Silva Coronado para el grupo 202037696_67."""

from __future__ import annotations

from typing import TypedDict


class RegistroPhocos(TypedDict):
    """Estructura tipada para cada registro del controlador Phocos MPPT."""

    hardware_source: str
    max_safe_value: float
    system_flag: bool


MPPT_PHOCOS: dict[str, RegistroPhocos] = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def ejecutar_tarea_2_ina219(
    voltaje_inicial: float = 24.0,
    max_ciclos: int = 15,
) -> None:
    """Simula la lógica de control del banco de baterías con sensor INA219."""
    print("\n--- Javier Silva | Tarea 2: Banco de Baterías (INA219) ---")
    chequeo_baterias = True
    voltios = voltaje_inicial
    contador_ciclos = 0

    while chequeo_baterias and contador_ciclos < max_ciclos:
        print(
            f"Ciclo {contador_ciclos + 1} | "
            f"Voltaje actual: {round(voltios, 2)} V"
        )
        if voltios > 30.0:
            print("PELIGRO: Sobretensión extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < 21.0:
            print("Protección: Desconexión de carga por descarga")
            voltios += 1.0
        elif 21.0 <= voltios <= 27.5:
            print("Protección: Sistema operativo en flotación")
            voltios += 0.2
        else:
            print("Protección: Disipador térmico activado")
            voltios -= 1.5

        contador_ciclos += 1

    print("Simulación de Tarea 2 finalizada.")


def consultar_registro_mppt(direccion: str) -> RegistroPhocos | None:
    """Consulta de forma segura un registro hexadecimal en MPPT_PHOCOS."""
    return MPPT_PHOCOS.get(direccion.strip())


def ejecutar_tarea_3_phocos(
    direcciones_prueba: list[str] | None = None,
) -> None:
    """Consulta y muestra los registros del controlador Phocos MPPT."""
    print("\n--- Javier Silva | Tarea 3: Registros Phocos MPPT ---")
    muestras = (
        ["0x10", "0x11", "0x15", "0x99"]
        if direcciones_prueba is None
        else direcciones_prueba
    )

    for direccion in muestras:
        registro = consultar_registro_mppt(direccion)
        if registro is not None:
            print(
                f"[OK] {direccion} -> "
                f"Origen: {registro.get('hardware_source')} | "
                f"Límite: {registro.get('max_safe_value')} | "
                f"Flag: {registro.get('system_flag')}"
            )
        else:
            print(f"[AVISO] La dirección '{direccion}' no existe en el mapa.")


def validar_frecuencia_red(frecuencias_nodo: list[float]) -> bool:
    """Valida iterativamente frecuencias de red en el rango 59.5-60.5 Hz."""
    for frecuencia in frecuencias_nodo:
        if frecuencia < 59.5 or frecuencia > 60.5:
            print(f"DESFASE DETECTADO: {frecuencia} Hz")
    return True


def ejecutar_tarea_4_frecuencia(
    frecuencias_prueba: list[float] | None = None,
) -> None:
    """Ejecuta la validación de frecuencia en inversores solares (Escenario 4)."""
    print("\n--- Javier Silva | Tarea 4: Frecuencia Inversor Solar ---")
    muestras = (
        [59.4, 59.5, 60.1, 60.5, 60.6]
        if frecuencias_prueba is None
        else frecuencias_prueba
    )
    estado = validar_frecuencia_red(muestras)
    print(f"Validación iterativa completada. Estado retorno: {estado}")