import time
from database import Database
from modelos import ClienteRegular

def evaluar_rendimiento():
    db = Database()
    inicio = time.time()
    
    print("Iniciando carga masiva de 1,000 registros...")
    for i in range(1000):
        c = ClienteRegular(f"ID-{i}", f"Cliente {i}", f"test{i}@mail.com", "912345678")
        db.guardar_cliente(c)
    
    fin = time.time()
    tiempo_total = fin - inicio
    print(f"Carga finalizada en: {tiempo_total:.4f} segundos")
    print(f"Promedio por registro: {(tiempo_total/1000):.4f} seg")

if __name__ == "__main__":
    evaluar_rendimiento()