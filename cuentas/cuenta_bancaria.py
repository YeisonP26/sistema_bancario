from abc import ABC, abstractmethod
from datetime import datetime

class CuentaBancaria(ABC):
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo
        self.creada = datetime.now()

    @abstractmethod
    def calcular_interes(self):
        pass

    @abstractmethod
    def aplicar_comision(self):
        pass

    def depositar(self, monto):
        self.saldo += monto

    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            return True
        return False

    # operador + transferencia
    def __add__(self, other):
        monto = float(input("Monto a transferir: "))
        if self.retirar(monto):
            other.depositar(monto)
            return True
        return False

    # comparacion por saldo
    def __gt__(self, other):
        return self.saldo > other.saldo

    def __str__(self):
        return f"{self.__class__.__name__} | Titular: {self.titular} | Saldo: {self.saldo}"
