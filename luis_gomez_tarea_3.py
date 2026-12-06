"""Módulo Tarea 3 - Consulta Automática de Registros MAX31865."""

import random

MAPA_MAX31865: dict[str, dict[str, object]] = {
    "0x00": {
        "status": True,
        "calib_val": 100,
        "limit": 120,
    },
    "0x01": {
        "status": True,
        "calib_val": 250,
        "limit": 400,
    },
    "0x02": {
        "status": False,
        "calib_val": 15,
        "limit": 50,
    },
}

NOMBRES_REGISTROS: dict[str, str] = {
    "configuracion": "0x00",
    "configuracion rtd": "0x00",
    "rtd msb": "0x01",
    "lectura resistencia": "0x01",
    "falla": "0x02",
    "umbral de falla": "0x02",
}

MAX_CONSULTAS = 5


def ejecutar_tarea_3_max31865() -> None:
    """Ejecuta consultas automáticas y seguras sobre MAPA_MAX31865."""
    opciones = list(MAPA_MAX31865.keys()) + list(NOMBRES_REGISTROS.keys())
    contador = 0

    print("=" * 48)
    print(" SISTEMA DE CONSULTA AUTOMATICA MAX31865")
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

        registro = MAPA_MAX31865.get(direccion)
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
    ejecutar_tarea_3_max31865()
