"""Módulo Tarea 3 - Auditoría de Registros Sensor RTD MAX31865."""

REGISTROS_MAX31865: dict[str, dict[str, object]] = {
    "0x00": {
        "nombre": "configuracion_rtd",
        "habilitado": True,
        "valor_actual": 85,
        "umbral_max": 120,
    },
    "0x01": {
        "nombre": "lectura_resistencia_msb",
        "habilitado": True,
        "valor_actual": 370,
        "umbral_max": 400,
    },
    "0x02": {
        "nombre": "detector_falla_circuito",
        "habilitado": False,
        "valor_actual": 15,
        "umbral_max": 50,
    },
    "0x03": {
        "nombre": "compensacion_linea",
        "habilitado": True,
        "valor_actual": 42,
        "umbral_max": 100,
    },
}


def ejecutar_tarea_3_max31865() -> None:
    """Audita los registros del sensor MAX31865 y evalúa márgenes."""
    print("=" * 55)
    print(" AUDITORIA DE REGISTROS RTD - SENSOR MAX31865")
    print("=" * 55)

    activos = 0
    for direccion, datos in REGISTROS_MAX31865.items():
        nombre = str(datos["nombre"])
        estado = bool(datos["habilitado"])
        actual = int(datos["valor_actual"])
        limite = int(datos["umbral_max"])

        if not estado:
            print(f"[{direccion}] {nombre:<24} -> DESHABILITADO")
            continue

        activos += 1
        margen = limite - actual
        diagnostico = "PRECAUCION" if margen <= 35 else "OPTIMO"

        print(
            f"[{direccion}] {nombre:<24} -> {diagnostico} "
            f"(Actual: {actual} | Margen: {margen})"
        )

    print("=" * 55)
    print(f"Total registros auditados activos: {activos}")


if __name__ == "__main__":
    ejecutar_tarea_3_max31865()

