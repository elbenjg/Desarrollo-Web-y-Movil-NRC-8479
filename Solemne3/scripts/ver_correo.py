"""Muestra el último correo de la bandeja de prueba (doble del servicio de correo) para una dirección.

Uso: py scripts\\ver_correo.py <correo>
Sirve para leer el código de verificación del registro, porque en este entorno los correos no salen del sistema.
"""
import sys

from pymongo import MongoClient

if len(sys.argv) != 2:
    sys.exit(__doc__)
correo = sys.argv[1].strip().lower()
mensaje = MongoClient("mongodb://localhost:27018").fn_clients.outbox.find_one({"para": correo}, sort=[("_id", -1)])
if not mensaje:
    sys.exit(f"No hay correos para {correo} en la bandeja de prueba.")
print(f"Para: {mensaje['para']}\nAsunto: {mensaje['asunto']}\n\n{mensaje['cuerpo']}")
