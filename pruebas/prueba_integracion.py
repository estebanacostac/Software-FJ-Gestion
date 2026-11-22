from modelos.sistema_gestion import SistemaGestion
from registro import logger
from modelos.excepciones import ReservaInvalidaError

# Crear el sistema
sistema = SistemaGestion()

# Registrar cliente
cliente = sistema.registrar_cliente(
    "123456789",
    "Esteban Acosta",
    "esteban@email.com",
    "3001234567"
)

# Registrar equipo
equipo = sistema.registrar_equipo("Portatil", 15000)

# Registrar servicio de alquiler
servicio = sistema.registrar_servicio("alquiler_equipos")

# Crear reserva de 3 horas
reserva = sistema.crear_reserva(
    cliente.obtener_id(),
    servicio.obtener_id(),
    3,
    [equipo.obtener_id()]
)

print("=== RESERVA CREADA ===")
print(reserva.mostrar_informacion())
print("Disponibilidad inicial:", equipo.esta_disponible())

# Confirmar reserva
try:
    sistema.confirmar_reserva(reserva.obtener_id())

except ReservaInvalidaError as error:
    logger.error(f"Error al confirmar reserva: {error}")

else:
    logger.info("Reserva confirmada exitosamente.")

print("\n=== RESERVA CONFIRMADA ===")
print(reserva.mostrar_informacion())
print("Disponibilidad después de confirmar:", equipo.esta_disponible())

# Finalizar reserva
sistema.finalizar_reserva(reserva.obtener_id())

print("\n=== RESERVA FINALIZADA ===")
print(reserva.mostrar_informacion())
print("Disponibilidad después de finalizar:", equipo.esta_disponible())

# ==========================================
# PRUEBA: INTENTAR RESERVAR UN EQUIPO OCUPADO
# ==========================================

# Crear una primera reserva y confirmarla
reserva1 = sistema.crear_reserva(
    cliente.obtener_id(),
    servicio.obtener_id(),
    2,
    [equipo.obtener_id()]
)

sistema.confirmar_reserva(reserva1.obtener_id())

print("\n=== PRIMERA RESERVA CONFIRMADA ===")
print("Disponibilidad del equipo:", equipo.esta_disponible())

# Crear una segunda reserva para el mismo equipo
reserva2 = sistema.crear_reserva(
    cliente.obtener_id(),
    servicio.obtener_id(),
    3,
    [equipo.obtener_id()]
)

print("\n=== INTENTANDO CONFIRMAR SEGUNDA RESERVA ===")

try:
    sistema.confirmar_reserva(reserva2.obtener_id())
    print("ERROR: El sistema permitió reservar un equipo ocupado.")

except Exception as e:
    print("Confirmación rechazada correctamente.")
    print("Motivo:", e)

print("\n=== ESTADO FINAL ===")
print("Primera reserva:", reserva1.mostrar_informacion())
print("Segunda reserva:", reserva2.mostrar_informacion())
print("Disponibilidad del equipo:", equipo.esta_disponible())

# ==========================================
# PRUEBA: CANCELAR UNA RESERVA CONFIRMADA
# ==========================================

# Crear un sistema independiente para esta prueba
sistema_cancelacion = SistemaGestion()

cliente_cancelacion = sistema_cancelacion.registrar_cliente(
    "987654321",
    "Cliente Prueba",
    "prueba@email.com",
    "3101234567"
)

equipo_cancelacion = sistema_cancelacion.registrar_equipo(
    "Portatil",
    15000
)

servicio_cancelacion = sistema_cancelacion.registrar_servicio(
    "alquiler_equipos"
)

# Crear y confirmar reserva
reserva3 = sistema_cancelacion.crear_reserva(
    cliente_cancelacion.obtener_id(),
    servicio_cancelacion.obtener_id(),
    2,
    [equipo_cancelacion.obtener_id()]
)

sistema_cancelacion.confirmar_reserva(reserva3.obtener_id())

print("\n=== RESERVA ANTES DE CANCELAR ===")
print(reserva3.mostrar_informacion())
print("Disponibilidad del equipo:", equipo_cancelacion.esta_disponible())

# Cancelar reserva
sistema_cancelacion.cancelar_reserva(reserva3.obtener_id())

print("\n=== RESERVA DESPUÉS DE CANCELAR ===")
print(reserva3.mostrar_informacion())
print("Disponibilidad del equipo:", equipo_cancelacion.esta_disponible())

# ==========================================
# PRUEBA: RESERVA Y CANCELACIÓN DE UNA SALA
# ==========================================

# Crear un sistema independiente para la prueba
sistema_salas = SistemaGestion()

# Registrar cliente
cliente_salas = sistema_salas.registrar_cliente(
    "456789123",
    "Cliente Sala",
    "salas@email.com",
    "3111234567"
)

# Registrar sala con tarifa de $30.000 por hora
sala = sistema_salas.registrar_sala("Sala de reuniones", 30000)

# Registrar servicio de reserva de salas
servicio_salas = sistema_salas.registrar_servicio("reserva_salas")

# Crear reserva de 2 horas
reserva_sala = sistema_salas.crear_reserva(
    cliente_salas.obtener_id(),
    servicio_salas.obtener_id(),
    2,
    [sala.obtener_id()]
)

print("\n=== RESERVA DE SALA CREADA ===")
print(reserva_sala.mostrar_informacion())
print("Disponibilidad inicial:", sala.esta_disponible())

# Confirmar reserva
sistema_salas.confirmar_reserva(reserva_sala.obtener_id())

print("\n=== RESERVA DE SALA CONFIRMADA ===")
print(reserva_sala.mostrar_informacion())
print("Disponibilidad después de confirmar:", sala.esta_disponible())

# Cancelar reserva
sistema_salas.cancelar_reserva(reserva_sala.obtener_id())

print("\n=== RESERVA DE SALA CANCELADA ===")
print(reserva_sala.mostrar_informacion())
print("Disponibilidad después de cancelar:", sala.esta_disponible())

# ==========================================
# PRUEBA: RESERVA DE ASESORÍA
# ==========================================

sistema_asesoria = SistemaGestion()

# Registrar cliente
cliente_asesoria = sistema_asesoria.registrar_cliente(
    "789456123",
    "Cliente Asesoria",
    "asesoria@email.com",
    "3121234567"
)

# Registrar servicio de asesoría a $50.000 por hora
servicio_asesoria = sistema_asesoria.registrar_servicio(
    "asesoria",
    nombre="Asesoría informática",
    tarifa_hora=50000
)

# Crear reserva de 2 horas, sin recursos físicos
reserva_asesoria = sistema_asesoria.crear_reserva(
    cliente_asesoria.obtener_id(),
    servicio_asesoria.obtener_id(),
    2,
    []
)

print("\n=== RESERVA DE ASESORÍA CREADA ===")
print(reserva_asesoria.mostrar_informacion())

# Confirmar reserva
sistema_asesoria.confirmar_reserva(
    reserva_asesoria.obtener_id()
)

print("\n=== RESERVA DE ASESORÍA CONFIRMADA ===")
print(reserva_asesoria.mostrar_informacion())

# Finalizar reserva
sistema_asesoria.finalizar_reserva(
    reserva_asesoria.obtener_id()
)

print("\n=== RESERVA DE ASESORÍA FINALIZADA ===")
print(reserva_asesoria.mostrar_informacion())

# ==========================================
# PRUEBA: DURACIONES INVÁLIDAS
# ==========================================

sistema_duracion = SistemaGestion()

# Registrar cliente
cliente_duracion = sistema_duracion.registrar_cliente(
    "111222333",
    "Cliente Duracion",
    "duracion@email.com",
    "3001112233"
)

# Registrar equipo y servicio
equipo_duracion = sistema_duracion.registrar_equipo(
    "Equipo de prueba",
    15000
)

servicio_duracion = sistema_duracion.registrar_servicio(
    "alquiler_equipos"
)

# Intentar crear reserva con duración de 0 horas
print("\n=== PRUEBA: DURACIÓN CERO ===")

try:
    sistema_duracion.crear_reserva(
        cliente_duracion.obtener_id(),
        servicio_duracion.obtener_id(),
        0,
        [equipo_duracion.obtener_id()]
    )
    print("ERROR: El sistema permitió una duración de cero.")

except Exception as e:
    print("Rechazo correcto de duración cero.")
    print("Motivo:", e)


# Intentar crear reserva con duración negativa
print("\n=== PRUEBA: DURACIÓN NEGATIVA ===")

try:
    sistema_duracion.crear_reserva(
        cliente_duracion.obtener_id(),
        servicio_duracion.obtener_id(),
        -3,
        [equipo_duracion.obtener_id()]
    )
    print("ERROR: El sistema permitió una duración negativa.")

except Exception as e:
    print("Rechazo correcto de duración negativa.")
    print("Motivo:", e)

# ==========================================
# PRUEBA: CLIENTES DUPLICADOS
# ==========================================

sistema_duplicados = SistemaGestion()

# Registrar primer cliente
cliente_original = sistema_duplicados.registrar_cliente(
    "123456789",
    "Cliente Original",
    "original@email.com",
    "3001111111"
)

print("\n=== PRIMER CLIENTE REGISTRADO ===")
print(cliente_original.mostrar_informacion())

# Intentar registrar otro cliente con el mismo documento
print("\n=== INTENTO DE REGISTRO DUPLICADO ===")

try:
    sistema_duplicados.registrar_cliente(
        "123456789",
        "Otro Cliente",
        "otro@email.com",
        "3002222222"
    )

    print("ERROR: El sistema permitió registrar un documento duplicado.")

except Exception as e:
    print("Duplicado rechazado correctamente.")
    print("Motivo:", e)

# Comprobar la cantidad de clientes registrados
print("\n=== CLIENTES REGISTRADOS ===")
print("Cantidad:", len(sistema_duplicados.listar_clientes()))

# ==========================================
# PRUEBA: CLIENTE O SERVICIO INEXISTENTE
# ==========================================

sistema_ids = SistemaGestion()

# Crear datos válidos para utilizar como referencia
cliente_ids = sistema_ids.registrar_cliente(
    "555666777",
    "Cliente Valido",
    "valido@email.com",
    "3005556677"
)

equipo_ids = sistema_ids.registrar_equipo(
    "Equipo de prueba",
    20000
)

servicio_ids = sistema_ids.registrar_servicio(
    "alquiler_equipos"
)

# ==========================================
# INTENTO CON CLIENTE INEXISTENTE
# ==========================================

print("\n=== CLIENTE INEXISTENTE ===")

try:
    sistema_ids.crear_reserva(
        "C999",
        servicio_ids.obtener_id(),
        2,
        [equipo_ids.obtener_id()]
    )

    print("ERROR: Se permitió una reserva con cliente inexistente.")

except Exception as e:
    print("Cliente inexistente rechazado correctamente.")
    print("Motivo:", e)


# ==========================================
# INTENTO CON SERVICIO INEXISTENTE
# ==========================================

print("\n=== SERVICIO INEXISTENTE ===")

try:
    sistema_ids.crear_reserva(
        cliente_ids.obtener_id(),
        "S999",
        2,
        [equipo_ids.obtener_id()]
    )

    print("ERROR: Se permitió una reserva con servicio inexistente.")

except Exception as e:
    print("Servicio inexistente rechazado correctamente.")
    print("Motivo:", e)

# ==========================================
# PRUEBA: TRANSICIONES DE ESTADO INVALIDAS
# ==========================================

sistema_estados = SistemaGestion()

# Registrar cliente
cliente_estados = sistema_estados.registrar_cliente(
    "888777666",
    "Cliente Estados",
    "estados@email.com",
    "3008887766"
)

# Registrar equipo
equipo_estados = sistema_estados.registrar_equipo(
    "Equipo Estados",
    20000
)

# Registrar servicio
servicio_estados = sistema_estados.registrar_servicio(
    "alquiler_equipos"
)

# Crear reserva
reserva_estados = sistema_estados.crear_reserva(
    cliente_estados.obtener_id(),
    servicio_estados.obtener_id(),
    2,
    [equipo_estados.obtener_id()]
)

print("\n=== INTENTO DE FINALIZAR RESERVA PENDIENTE ===")
print("Estado inicial:")
print(reserva_estados.mostrar_informacion())

try:
    sistema_estados.finalizar_reserva(
        reserva_estados.obtener_id()
    )

    print("ERROR: Se permitió finalizar una reserva pendiente.")

except Exception as e:
    print("Operación rechazada correctamente.")
    print("Motivo:", e)

print("Estado después del intento:", reserva_estados.mostrar_informacion())

# ==========================================
# PRUEBA: CONFIRMAR RESERVA CANCELADA
# ==========================================

sistema_cancelada = SistemaGestion()

cliente_cancelada = sistema_cancelada.registrar_cliente(
    "111222333",
    "Cliente Cancelado",
    "cancelado@email.com",
    "3001112223"
)

equipo_cancelada = sistema_cancelada.registrar_equipo(
    "Equipo Cancelado",
    25000
)

servicio_cancelada = sistema_cancelada.registrar_servicio(
    "alquiler_equipos"
)

reserva_cancelada = sistema_cancelada.crear_reserva(
    cliente_cancelada.obtener_id(),
    servicio_cancelada.obtener_id(),
    2,
    [equipo_cancelada.obtener_id()]
)

# Confirmamos la reserva
sistema_cancelada.confirmar_reserva(
    reserva_cancelada.obtener_id()
)

# Cancelamos la reserva
sistema_cancelada.cancelar_reserva(
    reserva_cancelada.obtener_id()
)

print("\n=== RESERVA CANCELADA ===")
print(reserva_cancelada.mostrar_informacion())
print("Disponibilidad del equipo:", equipo_cancelada.esta_disponible())

# Intentamos confirmar nuevamente
print("\n=== INTENTO DE CONFIRMAR RESERVA CANCELADA ===")

try:
    sistema_cancelada.confirmar_reserva(
        reserva_cancelada.obtener_id()
    )

    print("ERROR: Se permitió confirmar una reserva cancelada.")

except Exception as e:
    print("Confirmación rechazada correctamente.")
    print("Motivo:", e)

# Verificamos el estado final
print("\n=== ESTADO FINAL ===")
print(reserva_cancelada.mostrar_informacion())
print("Disponibilidad del equipo:", equipo_cancelada.esta_disponible())

# ==========================================
# PRUEBA: CANCELAR RESERVA FINALIZADA
# ==========================================

sistema_finalizada = SistemaGestion()

cliente_finalizada = sistema_finalizada.registrar_cliente(
    "555666777",
    "Cliente Finalizado",
    "finalizado@email.com",
    "3005556677"
)

equipo_finalizada = sistema_finalizada.registrar_equipo(
    "Equipo Finalizado",
    20000
)

servicio_finalizada = sistema_finalizada.registrar_servicio(
    "alquiler_equipos"
)

reserva_finalizada = sistema_finalizada.crear_reserva(
    cliente_finalizada.obtener_id(),
    servicio_finalizada.obtener_id(),
    2,
    [equipo_finalizada.obtener_id()]
)

# Confirmamos la reserva
sistema_finalizada.confirmar_reserva(
    reserva_finalizada.obtener_id()
)

# Finalizamos la reserva
sistema_finalizada.finalizar_reserva(
    reserva_finalizada.obtener_id()
)

print("\n=== RESERVA FINALIZADA ===")
print(reserva_finalizada.mostrar_informacion())
print("Disponibilidad del equipo:", equipo_finalizada.esta_disponible())

# Intentamos cancelar la reserva finalizada
print("\n=== INTENTO DE CANCELAR RESERVA FINALIZADA ===")

try:
    sistema_finalizada.cancelar_reserva(
        reserva_finalizada.obtener_id()
    )

    print("ERROR: Se permitió cancelar una reserva finalizada.")

except Exception as e:
    print("Cancelación rechazada correctamente.")
    print("Motivo:", e)

# Verificamos el estado final
print("\n=== ESTADO FINAL ===")
print(reserva_finalizada.mostrar_informacion())
print("Disponibilidad del equipo:", equipo_finalizada.esta_disponible())

# ==========================================
# PRUEBA: RECURSO INCOMPATIBLE CON EL SERVICIO
# ==========================================

sistema_incompatibilidad = SistemaGestion()

cliente_incompatibilidad = sistema_incompatibilidad.registrar_cliente(
    "222333444",
    "Cliente Incompatibilidad",
    "incompatibilidad@email.com",
    "3002223334"
)

# Creamos un equipo, no una sala
equipo_incompatibilidad = sistema_incompatibilidad.registrar_equipo(
    "Equipo Incompatible",
    15000
)

# Creamos un servicio de reserva de salas
servicio_sala_incompatibilidad = sistema_incompatibilidad.registrar_servicio(
    "reserva_salas"
)

print("\n=== PRUEBA DE RECURSO INCOMPATIBLE ===")

try:
    reserva_incompatibilidad = sistema_incompatibilidad.crear_reserva(
        cliente_incompatibilidad.obtener_id(),
        servicio_sala_incompatibilidad.obtener_id(),
        2,
        [equipo_incompatibilidad.obtener_id()]
    )

    print("ERROR: Se permitió reservar una sala utilizando un equipo.")

except Exception as e:
    print("Reserva rechazada correctamente.")
    print("Motivo:", e)

# ==========================================
# PRUEBA: SALA COMO RECURSO DE ALQUILER
# ==========================================

sistema_recurso_sala = SistemaGestion()

cliente_recurso_sala = sistema_recurso_sala.registrar_cliente(
    "333444555",
    "Cliente Recurso Sala",
    "recursosala@email.com",
    "3003334445"
)

# Creamos una sala
sala_recurso_sala = sistema_recurso_sala.registrar_sala(
    "Sala Incompatible",
    30000
)

# Creamos el servicio de alquiler de equipos
servicio_alquiler_incompatible = sistema_recurso_sala.registrar_servicio(
    "alquiler_equipos"
)

print("\n=== PRUEBA: SALA EN ALQUILER DE EQUIPOS ===")

try:
    reserva_recurso_sala = sistema_recurso_sala.crear_reserva(
        cliente_recurso_sala.obtener_id(),
        servicio_alquiler_incompatible.obtener_id(),
        2,
        [sala_recurso_sala.obtener_id()]
    )

    print("ERROR: Se permitió alquilar equipos utilizando una sala.")

except Exception as e:
    print("Reserva rechazada correctamente.")
    print("Motivo:", e)

try:
    print("\n=== PRUEBAS DE INTEGRACIÓN FINALIZADAS ===")

finally:
    logger.info("Ejecución de pruebas de integración finalizada.")