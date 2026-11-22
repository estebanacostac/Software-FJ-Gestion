from modelos.servicio import Servicio
from modelos.excepciones import ServicioInvalidoError


class Asesoria(Servicio):

    def __init__(self, id_entidad, nombre, tarifa_hora):
        super().__init__(id_entidad, nombre)

        # Validar tarifa
        if not isinstance(tarifa_hora, (int, float)) or isinstance(tarifa_hora, bool) or tarifa_hora <= 0:
            raise ServicioInvalidoError(
                "La tarifa de la asesoría debe ser mayor que cero."
            )

        self._tarifa_hora = tarifa_hora

    def validar_parametros(self, duracion, recursos):
        # Validar duración
        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool) or duracion <= 0:
            raise ServicioInvalidoError(
                "La duración de la asesoría debe ser mayor que cero."
            )

        # La asesoría no necesita recursos físicos
        if recursos:
            raise ServicioInvalidoError(
                "La asesoría no requiere equipos ni salas."
            )

    def calcular_costo(self, duracion, recursos):
        return self._tarifa_hora * duracion

    def mostrar_descripcion(self):
        return f"{self._nombre} - ${self._tarifa_hora:,.0f} COP por hora"

    def mostrar_informacion(self):
        return (
            f"ID: {self._id}\n"
            f"Servicio: {self._nombre}\n"
            f"Tipo: Asesoría\n"
            f"Tarifa por hora: ${self._tarifa_hora:,.0f} COP"
        )