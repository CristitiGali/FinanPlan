
class Categoria:

    def __init__(self, id, nombre, tipo):

        if tipo not in ("ingreso", "gasto"):
            raise ValueError("El tipo de categoria no es valido.")

        if not nombre.strip():
            raise ValueError("El nombre de la categoria es obligatorio.")

        self._id = id
        self._nombre = nombre
        self._tipo = tipo

    def obtener_nombre(self):
        return self._nombre

    def obtener_tipo(self):
        return self._tipo

    def obtener_id(self):
        return self._id


# Prueba de funcionamiento
if __name__ == "__main__":
    categoria = Categoria(1, "Alimentacion", "gasto")

    print("INFORMACION DE LA CATEGORIA")
    print("---------------------------")
    print("ID:", categoria.obtener_id())
    print("Nombre:", categoria.obtener_nombre())
    print("Tipo:", categoria.obtener_tipo())