
import hashlib
import secrets


class Usuario:

    def __init__(self, id, nombre, correo, contrasena):
        self._id = id
        self._nombre = nombre
        self._correo = correo

        # Generar una sal aleatoria para proteger la contraseña
        self._salt = secrets.token_hex(16)
        self._contrasena_hash = self._generar_hash(contrasena)

    def _generar_hash(self, contrasena):
        return hashlib.pbkdf2_hmac(
            "sha256",
            contrasena.encode("utf-8"),
            bytes.fromhex(self._salt),
            100000
        ).hex()

    def obtener_datos(self):
        return {
            "id": self._id,
            "nombre": self._nombre,
            "correo": self._correo
        }

    def actualizar_datos(self, nombre, correo):
        self._nombre = nombre
        self._correo = correo

    def obtener_id(self):
        return self._id

    def verificar_contrasena(self, contrasena):
        nuevo_hash = self._generar_hash(contrasena)

        return secrets.compare_digest(
            self._contrasena_hash,
            nuevo_hash
        )


# Prueba de funcionamiento
if __name__ == "__main__":

    usuario = Usuario(
        1,
        "Carlos",
        "carlos@gmail.com",
        "MiClave123"
    )

    print("DATOS DEL USUARIO")
    print(usuario.obtener_datos())

    print("\nVERIFICACION DE CONTRASEÑA")
    print("Contraseña correcta:",
          usuario.verificar_contrasena("MiClave123"))

    print("Contraseña incorrecta:",
          usuario.verificar_contrasena("123456"))
