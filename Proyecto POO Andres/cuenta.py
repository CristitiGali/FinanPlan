
from decimal import Decimal, InvalidOperation


class Cuenta:

    def __init__(self, id, nombre, saldo=0):
        self._id = id
        self._nombre = nombre
        self._saldo = self._convertir_monto(saldo)

        if self._saldo < 0:
            raise ValueError("El saldo inicial no puede ser negativo.")

    def _convertir_monto(self, monto):
        try:
            return Decimal(str(monto))
        except InvalidOperation:
            raise ValueError("El monto ingresado no es valido.")

    def depositar(self, monto):
        monto = self._convertir_monto(monto)

        if monto <= 0:
            raise ValueError("El deposito debe ser positivo.")

        self._saldo += monto

        return self._saldo

    def retirar(self, monto):
        monto = self._convertir_monto(monto)

        if monto <= 0:
            raise ValueError("El retiro debe ser positivo.")

        if monto > self._saldo:
            raise ValueError("Saldo insuficiente.")

        self._saldo -= monto

        return self._saldo

    def consultar_saldo(self):
        return self._saldo

    def obtener_id(self):
        return self._id


# Prueba de funcionamiento
if __name__ == "__main__":

    cuenta = Cuenta(1, "Cuenta de ahorros", 100000)

    print("INFORMACION DE LA CUENTA")
    print("Saldo inicial:", cuenta.consultar_saldo())

    print("\nREALIZANDO DEPOSITO")
    cuenta.depositar(50000)
    print("Saldo actual:", cuenta.consultar_saldo())

    print("\nREALIZANDO RETIRO")
    cuenta.retirar(30000)
    print("Saldo actual:", cuenta.consultar_saldo())

    print("\nIDENTIFICADOR DE CUENTA")
    print(cuenta.obtener_id())
