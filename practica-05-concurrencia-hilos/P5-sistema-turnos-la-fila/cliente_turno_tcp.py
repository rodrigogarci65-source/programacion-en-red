#!/usr/bin/env python3
import socket

def main():
    apodo = input("Tu apodo para la fila: ").strip() or "anonimo"
    with socket.create_connection(("127.0.0.1", 5000), timeout=5) as conexion:
        conexion.sendall(f"TURNO>{apodo}\n".encode("utf-8"))
        respuesta = conexion.recv(1024).decode("utf-8").strip()
        print(f"Respuesta del servidor: {respuesta}")

main()
