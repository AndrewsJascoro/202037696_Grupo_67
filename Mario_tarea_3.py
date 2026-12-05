# ==================================================
# ESCENARIO 1 - SENSOR BME680
# CONSULTA AUTOMATICA DE REGISTROS SIMULADOS
# ==================================================

import random

# 1. Diccionario anidado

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

# Opciones disponibles para consultas automaticas

opciones = list(mapa_bme680.keys())
opciones += list(nombres_registros.keys())

print("=" * 48)
print(" SISTEMA DE CONSULTA AUTOMATICA BME680")
print("=" * 48)

print("\nRegistros disponibles:")
print("0x60 - Configuracion de filtro")
print("0x61 - Control de gas")
print("0x62 - Datos de humedad")

# 4. Ciclo de busqueda automatizado

while contador < MAX_CONSULTAS:

    print("\n" + "-" * 48)
    print(f"Consulta {contador + 1} de {MAX_CONSULTAS}")

    # Seleccion aleatoria de registros
    entrada = random.choice(opciones)

    print(f"Entrada automatica: {entrada}")

    contador += 1

    # 5. Resolver nombre o direccion

    direccion = nombres_registros.get(entrada, entrada)

    # Normalizar direcciones hexadecimales

    if direccion.startswith("0x"):
        direccion = direccion.upper().replace("0X", "0x")

    # 6. Busqueda segura con .get()

    registro = mapa_bme680.get(direccion)

    if registro is None:
        print("\nRegistro no encontrado.")
        continue

    # 7. Recuperar parametros con .get()

    estado = registro.get("status", "No definido")
    calibracion = registro.get("calib_val", "No definido")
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
