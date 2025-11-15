from .cuenta_bancaria import CuentaBancaria

class CuentaAhorro(CuentaBancaria):
    def calcular_interes(self):
        return self.saldo * 0.02

    def aplicar_comision(self):
        return 0
