# ==================================================
# ESCENARIO 1 - SENSOR BME680
# CONSULTA DINAMICA DE REGISTROS SIMULADOS
# ==================================================

# 1. Diccionario anidado corregido

mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# 2. Nombres logicos definidos por el escenario

nombres_registros = {
    "filtro": "0x60",
    "configuracion de filtro": "0x60",
    "gas": "0x61",
    "control de gas": "0x61",
    "humedad": "0x62",
    "datos de humedad": "0x62"
}

# 3. Control de consultas

MAX_CONSULTAS = 5
contador = 0

print("=" * 48)
print(" SISTEMA DE CONSULTA DE REGISTROS BME680")
print("=" * 48)

print("\nRegistros disponibles:")
print("0x60 - Configuracion de filtro")
print("0x61 - Control de gas")
print("0x62 - Datos de humedad")

print("\nEscriba 'salir' para finalizar.")

# 4. Ciclo de busqueda controlado

while contador < MAX_CONSULTAS:

    print("\n" + "-" * 48)
    print(f"Consulta {contador + 1} de {MAX_CONSULTAS}")

    entrada = input(
        "Ingrese direccion hexadecimal o nombre: "
    ).strip().lower()

    if entrada == "salir":
        print("\nConsulta finalizada por el usuario.")
        break

    contador += 1

    # 5. Resolver nombre o direccion
    direccion = nombres_registros.get(
        entrada, entrada
    )

    # Normalizar direcciones hexadecimales
    if direccion.startswith("0x"):
        direccion = direccion.upper().replace("0X", "0x")

    # 6. Busqueda segura con .get()
    registro = mapa_bme680.get(direccion)

    if registro is None:
        print("\nRegistro no encontrado.")
        print("Verifique la direccion o el nombre.")
        continue

    # 7. Recuperar parametros con .get()
    estado = registro.get("status", "No definido")
    calibracion = registro.get(
        "calib_val", "No definido"
    )
    limite = registro.get("limit", "No definido")

    # 8. Mostrar resultados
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
