import logging

# Configuración del Log de Errores
logging.basicConfig(
    filename='gic_errors.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class ValidacionError(Exception):
    """Excepción para errores de reglas de negocio en SolutionTech."""
    def __init__(self, mensaje):
        self.mensaje = mensaje
        logging.error(f"ValidacionError: {mensaje}")
        super().__init__(self.mensaje)