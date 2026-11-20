from modelos.entidad import Entidad
from modelos.excepciones import DatosInvalidosError


class Equipo(Entidad):

    def __init__(self, id_entidad, nombre, tarifa_hora):
        super().__init__(id_entidad)

        # Validar los datos del equipo
        if not nombre or not nombre.strip():
            raise DatosInvalidosError("El nombre del equipo no puede estar vacío.")

        if not isinstance(tarifa_hora, (int, float)) or isinstance(tarifa_hora, bool) or tarifa_hora <= 0:
            raise DatosInvalidosError("La tarifa por hora debe ser mayor que cero.")

        self._nombre = nombre
        self._tarifa_hora = tarifa_hora
        self._disponible = True

    def obtener_tarifa_hora(self):
        return self._tarifa_hora

    def esta_disponible(self):
        return self._disponible

    def ocupar(self):
        if not self._disponible:
            raise DatosInvalidosError("El equipo no está disponible.")
        self._disponible = False

    def liberar(self):
        self._disponible = True

    def mostrar_informacion(self):
        return (
            f"ID: {self._id}\n"
            f"Equipo: {self._nombre}\n"
            f"Tarifa por hora: ${self._tarifa_hora:,.0f} COP\n"
            f"Disponibilidad: {'Disponible' if self._disponible else 'Ocupado'}"
        )