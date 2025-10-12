import mysql.connector
import logging
from mysql.connector import errorcode

# Configuración del logger
logger = logging.getLogger("mysql.connector") # Dónde mysql.connector es
#el nombre del logger (se puede especificar cualquier otro nombre)
logger.setLevel(logging.INFO) # Establece el nivel de registro (puedes
#ajustarlo según tus necesidades)

# Formateador para los mensajes de registro
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s -%(message)s")

# Manejador para mostrar los registros en la consola (pero es posible
#llevar los registros a un archivo también)
stream_handler = logging.StreamHandler()
stream_handler.setFormatter(formatter)
logger.addHandler(stream_handler)

# Método que nos permite conectar a una base de datos MySQL Server
def connect_to_mysql():
    try:
        return mysql.connector.connect(
    user='juan79',
    password='juan79-123',
    host='localhost',
    database='bd_python_ispc'
    )
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            logger.error("Usuario o password no válido.")
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            logger.error("La base de datos no existe.")
        else:
            logger.error(f"Se ha producido un error: {err}")
    return None