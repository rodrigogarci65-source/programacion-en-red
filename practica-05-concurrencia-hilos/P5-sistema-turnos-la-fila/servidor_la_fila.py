#!/usr/bin/env python3
import socket
import threading

PUERTO_TCP = 5000
PUERTO_UDP = 5001

# Contador compartido (sección crítica) y candado para evitar condiciones de carrera
contador_turnos = 0
candado = threading.Lock()

def atender_cliente_tcp(conexion, direccion):
    """Atiende a un cliente TCP que solicita turno con el formato TURNO>apodo."""
    global contador_turnos
    print(f"[TCP +] Conectado {direccion}")
    buffer = ""
    with conexion:
        while True:
            datos = conexion.recv(1024)
            if not datos:
                break
            buffer += datos.decode("utf-8")
            while "\n" in buffer:
                linea, buffer = buffer.split("\n", 1)
                linea = linea.strip()
                if linea.startswith("TURNO>"):
                    apodo = linea.split(">", 1)[1].strip() or "anonimo"
                    # Protegemos el incremento para que dos hilos no repitan turno
                    with candado:
                        contador_turnos += 1
                        mi_turno = contador_turnos
                    conexion.sendall(f"turno>{mi_turno}\n".encode("utf-8"))
                    print(f"[TCP] Turno #{mi_turno} asignado a '{apodo}' ({direccion})")
                else:
                    conexion.sendall("ERROR> Usa TURNO>apodo\n".encode("utf-8"))
    print(f"[TCP -] Conexión cerrada: {direccion}")

def atender_consultas_udp():
    """Hilo dedicado a responder consultas UDP (CUANTOS -> van>N)."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as servidor_udp:
        servidor_udp.bind(("0.0.0.0", PUERTO_UDP))
        print(f"[UDP] Escuchando consultas en puerto {PUERTO_UDP}")
        while True:
            datos, direccion = servidor_udp.recvfrom(1024)
            mensaje = datos.decode("utf-8").strip()
            if mensaje == "CUANTOS":
                with candado:
                    total = contador_turnos
                respuesta = f"van>{total}\n"
            else:
                respuesta = "ERROR> Consulta no reconocida\n"
            servidor_udp.sendto(respuesta.encode("utf-8"), direccion)
            print(f"[UDP] Consulta de {direccion} -> {respuesta.strip()}")

def main():
    # Lanzamos el hilo de consultas UDP como daemon
    hilo_udp = threading.Thread(target=atender_consultas_udp, daemon=True)
    hilo_udp.start()

    # Servidor principal TCP
    servidor_tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor_tcp.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor_tcp.bind(("0.0.0.0", PUERTO_TCP))
    servidor_tcp.listen()
    print(f"[TCP] Servidor LA FILA escuchando en puerto {PUERTO_TCP}")

    try:
        while True:
            conexion, direccion = servidor_tcp.accept()
            hilo = threading.Thread(
                target=atender_cliente_tcp,
                args=(conexion, direccion),
                daemon=True
            )
            hilo.start()
    except KeyboardInterrupt:
        print("\nServidor LA FILA detenido.")
    finally:
        servidor_tcp.close()

main()
