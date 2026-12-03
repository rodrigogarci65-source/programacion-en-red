#!/usr/bin/env python3
import http.server
import ssl

servidor = http.server.HTTPServer(("localhost", 8443), http.server.SimpleHTTPRequestHandler)
contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain("certificado.pem", "llave.pem")
servidor.socket = contexto.wrap_socket(servidor.socket, server_side=True)

print("Servidor HTTPS en https://localhost:8443")
try:
    servidor.serve_forever()
except KeyboardInterrupt:
    print("\nServidor HTTPS detenido.")
