#!/usr/bin/env python3
import requests

BASE = "https://localhost:8443"

r1 = requests.get(f"{BASE}/incidencias", verify="certificado.pem", timeout=10)
print("Con verify='certificado.pem':", r1.status_code, r1.json())

r2 = requests.get(f"{BASE}/incidencias", verify=False, timeout=10)
print("Con verify=False:", r2.status_code, r2.json())
