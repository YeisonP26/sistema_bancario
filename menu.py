from cuentas.cuenta_ahorro import CuentaAhorro
from cuentas.cuenta_corriente import CuentaCorriente
from cuentas.cuenta_inversion import CuentaInversion
from procesamiento import procesar_cuentas
from logs.logger import log

def main():
    cuentas = []

    while True:
        print("\n--- BANCO ---")
        print("1. Crear Cuenta Ahorro")
        print("2. Crear Cuenta Corriente")
        print("3. Crear Cuenta Inversión")
        print("4. Depositar")
        print("5. Retirar")
        print("6. Transferir")
        print("7. Procesar Cuentas")
        print("8. Mostrar todas")
        print("9. Salir")

        opc = input(">>> ")

        if opc == "1":
            t = input("Titular: ")
            cuentas.append(CuentaAhorro(t))
        elif opc == "2":
            t = input("Titular: ")
            cuentas.append(CuentaCorriente(t))
        elif opc == "3":
            t = input("Titular: ")
            cuentas.append(CuentaInversion(t))
        elif opc == "4":
            i = int(input("Cuenta #: "))
            m = float(input("Monto: "))
            cuentas[i].depositar(m)
            log(f"Depósito en {cuentas[i].titular}: {m}")
        elif opc == "5":
            i = int(input("Cuenta #: "))
            m = float(input("Monto: "))
            if cuentas[i].retirar(m):
                log(f"Retiro en {cuentas[i].titular}: {m}")
        elif opc == "6":
            a = int(input("Desde #: "))
            b = int(input("Hacia #: "))
            cuentas[a] + cuentas[b]
            log(f"Transferencia de {cuentas[a].titular} a {cuentas[b].titular}")
        elif opc == "7":
            procesar_cuentas(cuentas)
        elif opc == "8":
            for n, c in enumerate(cuentas):
                print(n, c)
        elif opc == "9":
            break

if __name__ == "__main__":
    main()
