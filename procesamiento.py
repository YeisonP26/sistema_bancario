def procesar_cuentas(cuentas):
    for c in cuentas:
        interes = c.calcular_interes()
        comision = c.aplicar_comision()
        c.saldo += interes
        c.saldo -= comision
