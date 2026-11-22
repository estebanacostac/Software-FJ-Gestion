from modelos.entidad import Entidad
from modelos.excepciones import ReservaInvalidaError, RecursoNoDisponibleError
from registro import logger

class Reserva(Entidad):

# Validaciones 
    def _validar_datos_basicos(self, cliente, servicio, duracion, recursos):
        if cliente is None: # Cliente no puede ser None
            raise ReservaInvalidaError("Debe proporcionar un cliente.")
        
        if servicio is None: # servicio no puede ser None
            raise ReservaInvalidaError("Debe indicar un servicio.")
        
        if not isinstance(duracion, (int,float)) or isinstance(duracion, bool) or duracion <= 0: # Duración debe ser numérica y mayor a 0
            raise ReservaInvalidaError("La duración debe ser mayor que cero.")

        if not isinstance(recursos, list):
            raise ReservaInvalidaError("Selecciones los recursos de la lista.")

        if not callable(getattr(servicio, "validar_parametros", None)):
            raise ReservaInvalidaError("El servicio no tiene un método de validación válido.")

        if not callable(getattr(servicio, "calcular_costo", None)): # Busca el método validar_parametros dentro del objeto, comprueba si lo que encontró se puede ejecutar, lanza nuestra excepción personalizada para informar que el objeto recibido no cumple lo esperado.
            raise ReservaInvalidaError("El servicio no tiene un método de cálculo de costo válido.")
        
        
        if not callable(getattr(servicio, "mostrar_descripcion", None)): # Validar que el servicio pueda proporcionar su descripción
            raise ReservaInvalidaError(
                "El servicio no tiene un método de descripción válido."
            )

    def __init__ (self, id_entidad, cliente, servicio, duracion, recursos):
        super().__init__(id_entidad) #Esto ejecuta el constructor de Entidad y establece el identificador heredado _id.

        self._validar_datos_basicos(cliente, servicio, duracion, recursos)

        servicio.validar_parametros(duracion, recursos)

        costo = servicio.calcular_costo(duracion, recursos) # Aquí guardamos temporalmente el resultado en una variable llamada costo.
        if not isinstance(costo, (int, float)) or isinstance(costo, bool) or costo <= 0: # Validación de que costo sea entero o decimal, no sea booleano y sea mayor que 0
            raise ReservaInvalidaError("El costo calculado por el servicio debe ser mayor que cero.")

        self._cliente = cliente
        self._servicio = servicio
        self._duracion = duracion
        self._recursos = recursos
        self._estado = "pendiente"
        self._costo_total = costo

    def confirmar(self):

    # Validar que la reserva se encuentre pendiente
        if self._estado != "pendiente":
            logger.error(
                f"Intento de confirmar reserva {self._id} "
                f"en estado {self._estado}"
            )
            raise ReservaInvalidaError(
                "Solo se pueden confirmar reservas que estén pendientes."
            )

    # Comprobar que todos los recursos estén disponibles
        for recurso in self._recursos:
            if not recurso.esta_disponible():
                logger.error(
                    f"Intento de confirmar reserva {self._id} "
                    f"con recurso no disponible: {recurso.obtener_id()}"
                )
                raise RecursoNoDisponibleError(
                    f"El recurso {recurso.obtener_id()} no está disponible. "
                    "Intente realizar una nueva reserva con los recursos disponibles."
                )

    # Ocupar los recursos una vez verificada su disponibilidad
        for recurso in self._recursos:
            recurso.ocupar()

    # Actualizar el estado de la reserva
        self._estado = "confirmada"
    

    def cancelar(self):
# Verificar el estado de la reserva

        if self._estado == "pendiente": 
            self._estado = "cancelada"

        elif self._estado == "confirmada":

            for recurso in self._recursos:
                recurso.liberar()
            self._estado = "cancelada"

        else:
            logger.error(
                f"Intento de cancelar reserva {self._id} "
                f"en estado {self._estado}"
            )
            raise ReservaInvalidaError(
                f"No se puede cancelar una reserva en estado {self._estado}."
            )
    def finalizar(self):

# Verificar que la reserva esté confirmada
        if self._estado != "confirmada":
            logger.error(
                f"Intento de finalizar reserva {self._id} "
                f"en estado {self._estado}"
            )
            raise ReservaInvalidaError(
                f"No se puede finalizar una reserva en estado {self._estado}."
            )

# Liberar los recursos asociados a la reserva
        for recurso in self._recursos:
            recurso.liberar()

# Actualizar el estado de la reserva
        self._estado = "finalizada"

    def mostrar_informacion(self):

# Construir el resumen de la reserva y sus datos asociados
        return (
            f"Reserva: {self._id}\n"
            f"Cliente:\n{self._cliente.mostrar_informacion()}\n"
            f"Servicio: {self._servicio.mostrar_descripcion()}\n"
            f"Duración: {self._duracion} horas\n"
            f"Estado: {self._estado}\n"
            f"Costo total: ${self._costo_total:,.0f} COP"
        )

    