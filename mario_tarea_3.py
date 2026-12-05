"""Módulo Tarea 3 - Escenario 1: Consulta Automática de Registros BME680."""

import random

MAPA_BME680: dict[str, dict[str, object]] = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100,
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200,
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90,
    },
}

NOMBRES_REGISTROS: dict[str, str] = {
    "filtro": "0x60",
    "configuracion de filtro": "0x60",
    "gas": "0x61",
    "control de gas": "0x61",
    "humedad": "0x62",
    "datos de humedad": "0x62",
}

MAX_CONSULTAS = 5


def ejecutar_tarea_3_bme680() -> None:
    """Ejecuta consultas automáticas y seguras sobre MAPA_BME680."""
    opciones = list(MAPA_BME680.keys()) + list(NOMBRES_REGISTROS.keys())
    contador = 0

    print("=" * 48)
    print(" SISTEMA DE CONSULTA AUTOMATICA BME680")
    print("=" * 48)

    while contador < MAX_CONSULTAS:
        print("\n" + "-" * 48)
        print(f"Consulta {contador + 1} de {MAX_CONSULTAS}")
        entrada = random.choice(opciones)
        print(f"Entrada automatica: {entrada}")
        contador += 1

        direccion = NOMBRES_REGISTROS.get(entrada, entrada)
        if direccion.startswith("0x"):
            direccion = "0x" + direccion[2:].upper()

        registro = MAPA_BME680.get(direccion)
        if registro is None:
            print("\nRegistro no encontrado.")
            continue

        estado = registro.get("status", "No definido")
        calibracion = registro.get("calib_val", "No definido")
        limite = registro.get("limit", "No definido")

        print("\nREGISTRO ENCONTRADO")
        print("=" * 40)
        print(f"Direccion    : {direccion}")
        print(f"Estado       : {estado}")
        print(f"Calibracion  : {calibracion}")
        print(f"Limite       : {limite}")
        print("=" * 40)
    else:
        print("\nSe alcanzo el limite de consultas.")

    print("\nPrograma finalizado correctamente.")


if __name__ == "__main__":
    ejecutar_tarea_3_bme680()