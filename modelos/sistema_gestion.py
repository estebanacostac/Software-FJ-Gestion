from modelos.cliente import Cliente
from modelos.equipo import Equipo
from modelos.sala import Sala
from modelos.reserva import Reserva


from modelos.alquiler_equipos import AlquilerEquipos
from modelos.reserva_salas import ReservaSalas
from modelos.asesoria import Asesoria

from modelos.excepciones import (
    ClienteDuplicadoError,
    DatosInvalidosError,
    ServicioInvalidoError,
    ReservaInvalidaError,
    RecursoNoDisponibleError
)

from registro import logger

class SistemaGestion:

    def __init__(self):

        # Colecciones para almacenar los objetos del sistema
        # El uso de un diccionario permite almacenar los objetos usando su identificador como clave
        self._clientes = {}
        self._servicios = {}
        self._recursos = {}
        self._reservas = {}

        # Contadores para generar identificadores únicos

        self._contadores = {
            "C": 0,
            "R": 0,
            "E": 0,
            "S": 0,
            "AE": 0,
            "RS": 0,
            "AS": 0
        }

# Registra la inicialización del sistema de gestión.
        logger.info("Sistema de gestión inicializado correctamente")

    def _generar_id(self, prefijo):

    # Incrementar el contador correspondiente al prefijo
        self._contadores[prefijo] += 1

    # Generar identificador con tres dígitos
        return f"{prefijo}{self._contadores[prefijo]:03d}"

    def registrar_cliente(self, documento, nombre, correo, telefono): # Crea un nuevo cliente

        try:
            for cliente in self._clientes.values():
                if cliente.obtener_documento() == documento:
                    raise ClienteDuplicadoError(
                        f"Ya existe un cliente registrado con documento {documento}."
                    )

        except ClienteDuplicadoError:

    # Registrar el intento de creación de un cliente duplicado.
            logger.error("Intento de registrar un cliente duplicado")

    # Propagar nuevamente la excepción.
            raise

    # Generar identificador único para el cliente
        id_cliente = self._generar_id("C")

    # Crear el objeto Cliente
        cliente = Cliente(id_cliente, documento, nombre, correo, telefono)

    # Almacenar el cliente en el diccionario
        self._clientes[id_cliente] = cliente

    # Registra en el log la creación exitosa del cliente.
        logger.info(f"Cliente registrado correctamente: {id_cliente}")

    # Retornar el cliente registrado
        return cliente

    def buscar_cliente(self, id_cliente):

    # Buscar el cliente por su identificador
        cliente = self._clientes.get(id_cliente)

    # Verificar si el cliente existe
        try:
            if cliente is None:
                raise DatosInvalidosError(
                    f"No se encontró un cliente con ID {id_cliente}."
                )

        except DatosInvalidosError:
    # Registrar el intento de búsqueda de un cliente inexistente.
            logger.error(f"Cliente no encontrado: {id_cliente}")

        # Propagar nuevamente la excepción.
            raise

    # Retornar el cliente encontrado
        return cliente

    def listar_clientes(self):
    # Verificar si existen clientes registrados
        if not self._clientes:
            return []

    # Retornar la lista de clientes registrados
        return list(self._clientes.values())

    def registrar_equipo(self, nombre, tarifa_hora):
    # Generar identificador del equipo
        id_equipo = self._generar_id("E")

    # Crear el objeto Equipo
        equipo = Equipo(id_equipo, nombre, tarifa_hora)

    # Almacenar el equipo en la colección de recursos
        self._recursos[id_equipo] = equipo

    # Registrar la creación exitosa del equipo.
        logger.info(f"Equipo registrado correctamente: {id_equipo}")

        return equipo

    def registrar_sala(self, nombre, tarifa_hora):
    # Generar identificador de la sala
        id_sala = self._generar_id("S")

    # Crear el objeto Sala
        sala = Sala(id_sala, nombre, tarifa_hora)

    # Almacenar la sala en la colección de recursos
        self._recursos[id_sala] = sala

     #Registrar la creación exitosa de la sala.
        logger.info(f"Sala registrada correctamente: {id_sala}")

        return sala

    def buscar_recurso(self, id_recurso):
        # Buscar el recurso por su identificador
        recurso = self._recursos.get(id_recurso)

    # Verificar si el recurso existe
        try:
            if recurso is None:
                raise DatosInvalidosError(
                    f"No se encontró un recurso con ID {id_recurso}."
                )

        except DatosInvalidosError:
        # Registrar la búsqueda de un recurso inexistente.
            logger.error(f"Recurso no encontrado: {id_recurso}")

        # Propagar nuevamente la excepción.
            raise

    # Retornar el recurso encontrado
        return recurso

    def listar_recursos(self):
    # Retornar todos los recursos registrados
        return list(self._recursos.values())

    def buscar_servicio(self, id_servicio):
    # Buscar el servicio por su identificador
        servicio = self._servicios.get(id_servicio)
    # Verificar si el servicio existe
        try:
            if servicio is None:
                raise ServicioInvalidoError(
                    f"No se encontró un servicio con ID {id_servicio}."
                )

        except ServicioInvalidoError:
    # Registrar la búsqueda de un servicio inexistente.
            logger.error(f"Servicio no encontrado: {id_servicio}")

    # Propagar nuevamente la excepción.
            raise

        return servicio

    def listar_servicios(self):
    # Retornar todos los servicios registrados
        return list(self._servicios.values())

    def registrar_servicio(self, tipo, nombre=None, tarifa_hora=None):
    # Normalizar el tipo de servicio
        tipo = tipo.lower().strip()

    # Crear el servicio según su tipo
        if tipo == "alquiler_equipos":
            id_servicio = self._generar_id("AE")
            servicio = AlquilerEquipos(id_servicio, nombre or "Alquiler de equipos")

        elif tipo == "reserva_salas":
            id_servicio = self._generar_id("RS")
            servicio = ReservaSalas(id_servicio, nombre or "Reserva de salas")

        elif tipo == "asesoria":
            id_servicio = self._generar_id("AS")

            if tarifa_hora is None:
                raise ServicioInvalidoError(
                    "Debe especificar la tarifa por hora de la asesoría."
                )

            servicio = Asesoria(
            id_servicio,
            nombre or "Asesoría",
            tarifa_hora
        )

        else:
            raise ServicioInvalidoError(
                f"El tipo de servicio '{tipo}' no es válido."
            )

    # Almacenar el servicio en la colección
        self._servicios[id_servicio] = servicio

    # Registra la creación exitosa del servicio.
        logger.info(f"Servicio creado correctamente: {id_servicio} ({tipo})")

    # Retornar el servicio creado
        return servicio

    def crear_reserva(self, id_cliente, id_servicio, duracion, ids_recursos):
    # Buscar el cliente
        cliente = self.buscar_cliente(id_cliente)

    # Buscar el servicio
        servicio = self.buscar_servicio(id_servicio)

    # Buscar los recursos solicitados
        recursos = []

        for id_recurso in ids_recursos:
            recurso = self.buscar_recurso(id_recurso)
            recursos.append(recurso)


    # Generar identificador de la reserva
        id_reserva = self._generar_id("R")

    # Crear la reserva
        try:
            reserva = Reserva(
                id_reserva,
                cliente,
                servicio,
                duracion,
                recursos
            )
            # Almacenar la reserva en el sistema.
            self._reservas[id_reserva] = reserva

        except (ReservaInvalidaError, RecursoNoDisponibleError) as error:
            logger.error(f"Error al crear reserva {id_reserva}: {error}")
            raise type(error)(str(error)) from error 

    # Retornar la reserva creada
        return reserva

    def buscar_reserva(self, id_reserva):
     # Buscar la reserva por su identificador
        reserva = self._reservas.get(id_reserva)

    # Verificar si la reserva existe
        try:
            if reserva is None:
                raise ReservaInvalidaError(
                    f"No se encontró una reserva con ID {id_reserva}."
                )

        except ReservaInvalidaError:
        # Registrar la búsqueda de una reserva inexistente.
            logger.error(f"Reserva no encontrada: {id_reserva}")

        # Propagar nuevamente la excepción.
            raise

    # Retornar la reserva encontrada
        return reserva

    def listar_reservas(self):
    # Retornar todas las reservas registradas
        return list(self._reservas.values())

    def confirmar_reserva(self, id_reserva):
    # Buscar la reserva
        reserva = self.buscar_reserva(id_reserva)

    # Confirmar la reserva
        reserva.confirmar()
    # Registrar la confirmación exitosa de la reserva.
        logger.info(f"Reserva confirmada correctamente: {id_reserva}")
        
        return reserva

    def cancelar_reserva(self, id_reserva):
    # Buscar la reserva
        reserva = self.buscar_reserva(id_reserva)

    # Cancelar la reserva
        reserva.cancelar()

# Registrar la cancelación de la reserva.
        logger.info(f"Reserva cancelada correctamente: {id_reserva}")

        return reserva

    def finalizar_reserva(self, id_reserva):
    # Buscar la reserva
        reserva = self.buscar_reserva(id_reserva)

    # Finalizar la reserva
        reserva.finalizar()

        logger.info(f"Reserva finalizada correctamente: {id_reserva}")  
        
        return reserva

    