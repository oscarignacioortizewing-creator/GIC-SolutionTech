# api_service.py
try:
    import requests
except ImportError:
    requests = None

class APIService:
    @staticmethod
    def validar_cliente_externo(email):
        print(f"🌐 Validando email en API externa: {email}")
        # Si requests está instalado, aquí iría la lógica real. 
        # Por ahora, simulamos éxito.
        return True

    @staticmethod
    def enviar_notificacion(nombre):
        print(f"📩 Enviando notificación automática a: {nombre}")