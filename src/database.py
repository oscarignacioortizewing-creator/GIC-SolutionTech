import sqlite3
import logging
from modelos import ClienteRegular, ClientePremium

class Database:
    def __init__(self):
        try:
            self.conn = sqlite3.connect("solutiontech.db")
            self.cursor = self.conn.cursor()
            self._crear_tabla()
        except sqlite3.Error as e:
            logging.error(f"Error crítico de Base de Datos: {e}")
            raise

    def _crear_tabla(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id TEXT PRIMARY KEY, nombre TEXT, email TEXT, 
                telefono TEXT, tipo TEXT, descuento INTEGER
            )
        """)
        self.conn.commit()

    def guardar_cliente(self, cliente):
        try:
            desc = cliente.descuento if isinstance(cliente, ClientePremium) else 0
            tipo = "Premium" if isinstance(cliente, ClientePremium) else "Regular"
            self.cursor.execute("INSERT OR REPLACE INTO clientes VALUES (?,?,?,?,?,?)", 
                               (cliente.id_cliente, cliente.nombre, cliente.email, 
                                cliente.telefono, tipo, desc))
            self.conn.commit()
        except sqlite3.Error as e:
            logging.error(f"Error al guardar registro {cliente.id_cliente}: {e}")
            raise

    def obtener_todos(self):
        self.cursor.execute("SELECT * FROM clientes")
        filas = self.cursor.fetchall()
        objetos = []
        for f in filas:
            if f[4] == "Premium":
                objetos.append(ClientePremium(f[0], f[1], f[2], f[3], f[5]))
            else:
                objetos.append(ClienteRegular(f[0], f[1], f[2], f[3]))
        return objetos