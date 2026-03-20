import tkinter as tk
from tkinter import messagebox
from modelos import ClienteRegular, ClientePremium
from database import Database
from excepciones import ValidacionError

class GICApp:
    def __init__(self, root):
        self.db = Database()
        self.root = root
        self.root.title("SolutionTech GIC Pro")

        # Configuración de UI
        tk.Label(root, text="ID Cliente:").pack()
        self.ent_id = tk.Entry(root); self.ent_id.pack()
        
        tk.Label(root, text="Nombre Completo:").pack()
        self.ent_nom = tk.Entry(root); self.ent_nom.pack()
        
        tk.Label(root, text="Email:").pack()
        self.ent_mail = tk.Entry(root); self.ent_mail.pack()

        tk.Label(root, text="Teléfono (9 dígitos):").pack()
        self.ent_tel = tk.Entry(root); self.ent_tel.pack()

        tk.Label(root, text="Tipo (R=Regular / P=Premium):").pack()
        self.ent_tipo = tk.Entry(root); self.ent_tipo.pack()

        tk.Label(root, text="% Descuento (Solo Premium):").pack()
        self.ent_desc = tk.Entry(root); self.ent_desc.pack()

        tk.Button(root, text="Guardar / Actualizar", command=self.guardar, bg="lightblue").pack(pady=5)
        tk.Button(root, text="Ver Listado en Consola", command=self.enlistar, bg="lightgreen").pack(pady=5)

    def guardar(self):
        try:
            tipo = self.ent_tipo.get().upper()
            id_c = self.ent_id.get()
            nom = self.ent_nom.get()
            mail = self.ent_mail.get()
            tel = self.ent_tel.get()
            
            if tipo == "P":
                try:
                    desc = int(self.ent_desc.get() or 0)
                except ValueError:
                    raise ValidacionError("El descuento debe ser un valor numérico.")
                nuevo = ClientePremium(id_c, nom, mail, tel, desc)
            else:
                nuevo = ClienteRegular(id_c, nom, mail, tel)
            
            self.db.guardar_cliente(nuevo)
            messagebox.showinfo("Éxito", "Operación exitosa.")
        except ValidacionError as e:
            messagebox.showwarning("Validación", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"Fallo inesperado: {e}")

    def enlistar(self):
        print("\n" + "="*60)
        print("REPORTE ACTUAL DE CLIENTES - SOLUTIONTECH")
        print("="*60)
        for c in self.db.obtener_todos():
            print(c.mostrar_detalle())
        print("="*60 + "\n")

if __name__ == "__main__":
    root = tk.Tk()
    app = GICApp(root)
    root.mainloop()