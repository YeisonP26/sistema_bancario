from .cuenta_bancaria import CuentaBancaria

class CuentaInversion(CuentaBancaria):
    def __init__(self, titular, saldo=0, rendimiento=0.05):
        super().__init__(titular, saldo)
        self.rendimiento = rendimiento

    def calcular_interes(self):
        return self.saldo * self.rendimiento

    def aplicar_comision(self):
        return 0
