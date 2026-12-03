#!/usr/bin/env python3
import xmlrpc.client

servidor = xmlrpc.client.ServerProxy("http://127.0.0.1:5000")

apodo = input("Tu apodo para la fila: ").strip() or "anonimo"
mi_turno = servidor.tomar_turno(apodo)
total = servidor.cuantos_van()

print(f"Turno asignado: {mi_turno}")
print(f"Total de turnos en la fila: {total}")

