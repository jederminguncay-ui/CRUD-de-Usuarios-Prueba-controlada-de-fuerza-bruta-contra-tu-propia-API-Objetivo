import requests

url = "http://127.0.0.1:8000/login"
username = "jedermin"

passwords = ["12", "admin", "8022", "test", "root"]

for pwd in passwords:
    r = requests.post(url, params={
        "username": username,
        "password": pwd
    })

    print(f"Probando {pwd}: {r.json()}")

    if r.json()["mensaje"] == "Login exitoso":
        print("CONTRASEÑA ENCONTRADA:", pwd)
        break
    