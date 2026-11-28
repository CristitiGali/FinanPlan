
from decimal import Decimal, InvalidOperation


class Presupuesto:

    def __init__(self, id, categoria_id, limite):

        self._id = id
        self._categoria_id = categoria_id
        self._limite = self._convertir_monto(limite)
        self._gastado = Decimal("0")

        if self._limite <= 0:
            raise ValueError("El limite debe ser positivo.")

    def _convertir_monto(self, monto):
        try:
            return Decimal(str(monto))
        except InvalidOperation:
            raise ValueError("El monto ingresado no es valido.")

    def registrar_gasto(self, monto):

        monto = self._convertir_monto(monto)

        if monto <= 0:
            raise ValueError("El gasto debe ser positivo.")

        self._gastado += monto

        return self.verificar_alerta()

    def consultar_disponible(self):
        return self._limite - self._gastado

    def verificar_alerta(self):

        porcentaje = self._gastado / self._limite

        if porcentaje >= 1:
            return "Presupuesto excedido."

        elif porcentaje >= Decimal("0.8"):
            return "Alerta: has utilizado el 80% o mas."

        return "Presupuesto dentro del limite."


# Prueba de funcionamiento
if __name__ == "__main__":

    presupuesto = Presupuesto(1, 1, 500000)

    print("CONTROL DE PRESUPUESTO")
    print("----------------------")

    print("Limite:", presupuesto._limite)

    print("\nPrimer gasto: $200000")
    print(presupuesto.registrar_gasto(200000))

    print("\nSegundo gasto: $150000")
    print(presupuesto.registrar_gasto(150000))

    print("\nTercer gasto: $200000")
    print(presupuesto.registrar_gasto(200000))

    print("\nDinero disponible:",
          presupuesto.consultar_disponible())
