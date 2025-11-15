from datetime import datetime

def log(mensaje):
    with open("logs/transacciones.log", "a") as f:
        f.write(f"{datetime.now()} - {mensaje}\n")
