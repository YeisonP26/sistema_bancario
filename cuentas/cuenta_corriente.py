from .cuenta_bancaria import CuentaBancaria

class CuentaCorriente(CuentaBancaria):
    def __init__(self, titular, saldo=0, sobregiro=300):
        super().__init__(titular, saldo)
        self.sobregiro = sobregiro

    def retirar(self, monto):
        if monto <= self.saldo + self.sobregiro:
            self.saldo -= monto
            return True
        return False

    def calcular_interes(self):
        return 0

    def aplicar_comision(self):
        comision = 5
        self.saldo -= comision
        return comision
