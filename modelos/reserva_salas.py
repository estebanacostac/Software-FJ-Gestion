from modelos.servicio import Servicio
from modelos.sala import Sala
from modelos.excepciones import ServicioInvalidoError


class ReservaSalas(Servicio):

    def __init__(self, id_entidad, nombre="Reserva de salas"):
        super().__init__(id_entidad, nombre)

    def validar_parametros(self, duracion, recursos):
        # Validar duración
        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool) or duracion <= 0:
            raise ServicioInvalidoError(
                "La duración de la reserva debe ser mayor que cero."
            )

        # Exigir una única sala
        if len(recursos) != 1:
            raise ServicioInvalidoError(
                "Debe seleccionar exactamente una sala."
            )

        # Validar tipo de recurso
        if not isinstance(recursos[0], Sala):
            raise ServicioInvalidoError(
                "El servicio de reserva de salas requiere un recurso de tipo Sala."
            )

    def calcular_costo(self, duracion, recursos):
        # Obtener la tarifa de la sala seleccionada
        tarifa_hora = recursos[0].obtener_tarifa_hora()

        # Calcular costo según duración
        return tarifa_hora * duracion

    def mostrar_descripcion(self):
        return self._nombre

    def mostrar_informacion(self):
        return (
            f"ID: {self._id}\n"
            f"Servicio: {self._nombre}\n"
            f"Tipo: Reserva de salas"
        )