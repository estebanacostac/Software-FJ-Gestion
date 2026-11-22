import logging

logger = logging.getLogger("SoftwareFJ") # Creamos el objeto encargado de gestionar los registros
logger.setLevel(logging.DEBUG) # Define el nivel mínimo de mensajes que el logger permitirá registrar

archivo_logs = logging.FileHandler("software_fj.log", encoding="utf-8") # Creamos el manejador que se encarga de escribir los loggins

logger.addHandler(archivo_logs) # Recibe, administra y escribe los mensajes en un archivo

formato = logging.Formatter( # Formato que va a llevar el registro de eventos, incluyendo fecha, nivel de severidad y descripción
    "%(asctime)s - %(levelname)s - %(message)s"
)

archivo_logs.setFormatter(formato) # Hace que se aplique el formato definido al escribir los registros en el log

logger.debug("Mensaje de prueba DEBUG")
logger.info("Sistema iniciado correctamente")
logger.warning("Mensaje de prueba WARNING")
logger.error("Mensaje de prueba ERROR")
logger.critical("Mensaje de prueba CRITICAL")