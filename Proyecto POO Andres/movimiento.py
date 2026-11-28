
from decimal import Decimal, InvalidOperation
from datetime import date


class Movimiento:

    def __init__(self, id, tipo, monto, descripcion,
                 categoria_id, cuenta_id, fecha=None):

        if tipo not in ("ingreso", "gasto"):
            raise ValueError("El tipo de movimiento no es valido.")

        self._id = id
        self._tipo = tipo
        self._monto = self._convertir_monto(monto)
        self._descripcion = descripcion
        self._categoria_id = categoria_id
        self._cuenta_id = cuenta_id
        self._fecha = fecha or date.today().isoformat()

        if self._monto <= 0:
            raise ValueError("El monto debe ser positivo.")

    def _convertir_monto(self, monto):
        try:
            return Decimal(str(monto))
        except InvalidOperation:
            raise ValueError("El monto ingresado no es valido.")

    def obtener_detalles(self):
        return {
            "id": self._id,
            "tipo": self._tipo,
            "monto": str(self._monto),
            "descripcion": self._descripcion,
            "categoria_id": self._categoria_id,
            "cuenta_id": self._cuenta_id,
            "fecha": self._fecha
        }


# Prueba de funcionamiento
if __name__ == "__main__":
    movimiento = Movimiento(
        1,
        "ingreso",
        500000,
        "Pago de salario",
        1,
        1
    )

    print("REGISTRO DE MOVIMIENTO")
    print("----------------------")

    detalles = movimiento.obtener_detalles()

    for clave, valor in detalles.items():
        print(f"{clave}: {valor}")