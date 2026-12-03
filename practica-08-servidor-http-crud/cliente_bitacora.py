#!/usr/bin/env python3
import requests

BASE = "http://localhost:8001"

# 1. Crear incidencias (POST)
r1 = requests.post(
    f"{BASE}/incidencias",
    json={"tipo": "alerta", "descripcion": "Escaneo de puertos"},
    timeout=10
)
print("POST 1:", r1.status_code, r1.json())
creada = r1.json()

r2 = requests.post(
    f"{BASE}/incidencias",
    json={"tipo": "vulnerabilidad", "descripcion": "SSH con contraseña débil"},
    timeout=10
)
print("POST 2:", r2.status_code, r2.json())

# 2. Consultar con filtros combinados (GET)
r_filtro = requests.get(
    f"{BASE}/incidencias",
    params={"tipo": "alerta", "estado": "abierta"},
    timeout=10
)
print("GET filtro combinado:", r_filtro.status_code, r_filtro.json())

# 3. Modificar parcialmente (PATCH)
r_patch = requests.patch(
    f"{BASE}/incidencias/{creada['id']}",
    json={"estado": "resuelta"},
    timeout=10
)
print("PATCH estado:", r_patch.status_code, r_patch.json())

# 4. Reemplazar completo (PUT)
r_put = requests.put(
    f"{BASE}/incidencias/{creada['id']}",
    json={"tipo": "incidente", "descripcion": "Incidente reevaluado completo"},
    timeout=10
)
print("PUT reemplazo:", r_put.status_code, r_put.json())

# 5. Validar error 400 (estado inválido) y 404 (id inexistente)
r_400 = requests.post(
    f"{BASE}/incidencias",
    json={"tipo": "alerta", "descripcion": "Prueba", "estado": "inventado"},
    timeout=10
)
print("POST estado inválido (400):", r_400.status_code, r_400.json())

r_404 = requests.get(f"{BASE}/incidencias/999", timeout=10)
if r_404.status_code == 404:
    print("GET 404:", r_404.json()["error"])

# 6. Eliminar segunda incidencia (DELETE)
r_del = requests.delete(f"{BASE}/incidencias/{r2.json()['id']}", timeout=10)
print("DELETE:", r_del.status_code)

# 7. Auditoría del servidor (/contadores y /logs)
print("CONTADORES:", requests.get(f"{BASE}/contadores", timeout=10).json())
print("LOGS:", requests.get(f"{BASE}/logs", timeout=10).json())
