#!/usr/bin/env python3
from xmlrpc.server import SimpleXMLRPCServer
from socketserver import ThreadingMixIn
import threading

class ServidorRPCMultihilo(ThreadingMixIn, SimpleXMLRPCServer):
    daemon_threads = True

contador_turnos = 0
candado = threading.Lock()

def tomar_turno(apodo):
    global contador_turnos
    apodo_limpio = str(apodo).strip() or "anonimo"
    with candado:
        contador_turnos += 1
        mi_turno = contador_turnos
    print(f"[RPC] Turno #{mi_turno} asignado a '{apodo_limpio}'")
    return mi_turno

def cuantos_van():
    with candado:
        total = contador_turnos
    print(f"[RPC] Consulta cuantos_van() -> {total}")
    return total

servidor = ServidorRPCMultihilo(("0.0.0.0", 5000), allow_none=True)
servidor.register_function(tomar_turno, "tomar_turno")
servidor.register_function(cuantos_van, "cuantos_van")

print("Servidor LA FILA RPC escuchando en puerto 5000 ...")
try:
    servidor.serve_forever()
except KeyboardInterrupt:
    print("\nServidor detenido.")
