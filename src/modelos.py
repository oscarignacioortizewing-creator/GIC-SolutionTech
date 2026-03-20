import re
from excepciones import ValidacionError

class Cliente:
    def __init__(self, id_cliente: str, nombre: str, email: str, telefono: str):
        self.__id_cliente = self._validar_requerido(id_cliente, "ID")
        self.nombre = self._validar_requerido(nombre, "Nombre")
        self.email = self._validar_email(email)
        self.telefono = self._validar_telefono(telefono)

    def _validar_requerido(self, valor: str, campo: str) -> str:
        if not valor or not str(valor).strip():
            raise ValidacionError(f"El campo {campo} es obligatorio.")
        return valor.strip()

    def _validar_email(self, email: str) -> str:
        patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(patron, email):
            raise ValidacionError(f"Email inválido: {email}")
        return email.lower()

    def _validar_telefono(self, telefono: str) -> str:
        """Valida exactamente 9 dígitos numéricos."""
        solo_numeros = re.sub(r'\D', '', telefono)
        if len(solo_numeros) != 9:
            raise ValidacionError(f"El teléfono debe tener 9 dígitos (Ingresados: {len(solo_numeros)})")
        return solo_numeros

    @property
    def id_cliente(self): return self.__id_cliente

    def mostrar_detalle(self):
        return f"ID: {self.__id_cliente} | Nombre: {self.nombre} | Email: {self.email} | Tel: {self.telefono}"

class ClienteRegular(Cliente):
    def mostrar_detalle(self):
        return f"[REGULAR] {super().mostrar_detalle()} | Soporte: Estándar"

class ClientePremium(Cliente):
    def __init__(self, id_cliente, nombre, email, telefono, descuento: int):
        super().__init__(id_cliente, nombre, email, telefono)
        self.descuento = descuento

    def mostrar_detalle(self):
        return f"[PREMIUM] {super().mostrar_detalle()} | Descuento: {self.descuento}% | Soporte: VIP"