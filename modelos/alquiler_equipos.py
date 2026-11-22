from modelos.servicio import Servicio
from modelos.equipo import Equipo
from modelos.excepciones import ServicioInvalidoError


class AlquilerEquipos(Servicio):

    def __init__(self, id_entidad, nombre="Alquiler de equipos"):
        super().__init__(id_entidad, nombre)

    def validar_parametros(self, duracion, recursos):
        # Validar duración
        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool) or duracion <= 0:
            raise ServicioInvalidoError(
                "La duración del alquiler debe ser mayor que cero."
            )

        # Verificar que se hayan seleccionado equipos
        if not recursos:
            raise ServicioInvalidoError(
                "Debe seleccionar al menos un equipo para el alquiler."
            )

        # Verificar que todos los recursos sean equipos
        if not all(isinstance(recurso, Equipo) for recurso in recursos):
            raise ServicioInvalidoError(
                "El alquiler de equipos solo admite recursos de tipo Equipo."
            )

    def calcular_costo(self, duracion, recursos):
        # Sumar las tarifas por hora de los equipos
        tarifa_total = sum(
            recurso.obtener_tarifa_hora() for recurso in recursos
        )

        # Calcular costo según duración
        return tarifa_total * duracion

    def mostrar_descripcion(self):
        return self._nombre

    def mostrar_informacion(self):
        return (
            f"ID: {self._id}\n"
            f"Servicio: {self._nombre}\n"
            f"Tipo: Alquiler de equipos"
        )