from modelos.entidad import Entidad
from modelos.excepciones import DatosInvalidosError


class Cliente(Entidad): # Crea la clase cliente que hereda de la clase abstracta entidad

    def __init__(self, id_entidad, documento, nombre, correo, telefono):
        super().__init__(id_entidad)

        # Validar todos los datos antes de almacenarlos.

        self._validar_documento(documento)
        self._validar_nombre(nombre)
        self._validar_correo(correo)
        self._validar_telefono(telefono)

        self._documento = documento
        self._nombre = nombre
        self._correo = correo
        self._telefono = telefono

    def obtener_documento(self):
        return self._documento

    def _validar_documento(self, documento):
        if not documento or not documento.isdigit(): # Comprueba que los datos introducidos sean solo dígitos
            raise DatosInvalidosError(
                "El documento debe contener únicamente números."
            )

    def _validar_nombre(self, nombre):
        # Comprueba que el nombre no esté vacío o contenga únicamente espacios.

        if not nombre or not nombre.strip():
            raise DatosInvalidosError(
                "El nombre no puede estar vacío."
            )
        # Comprueba que el nombre contenga únicamente letras y espacios.
        if not all(palabra.isalpha() for palabra in nombre.split()):
            raise DatosInvalidosError(
                "El nombre solo puede contener letras y espacios."
            )

    def _validar_correo(self, correo):
        # Comprueba que exista un correo y que tenga una estructura básica de dirección electrónica.

        if not correo or "@" not in correo or "." not in correo.split("@")[-1]: # Separa el correo por @ y obtiene la última parte, donde esperamos encontrar el dominio.
            raise DatosInvalidosError(
                "El correo electrónico no tiene un formato válido."
            )
        
    def _validar_telefono(self, telefono):
        # Comprueba que el teléfono no esté vacío y que contenga únicamente dígitos.

        if not telefono or not telefono.isdigit():
            raise DatosInvalidosError(
                "El teléfono debe contener únicamente números."
            )

    def mostrar_informacion(self):
        return (
            f"ID: {self._id}\n"
            f"Documento: {self._documento}\n"
            f"Nombre: {self._nombre}\n"
            f"Correo: {self._correo}\n"
            f"Teléfono: {self._telefono}"
        )