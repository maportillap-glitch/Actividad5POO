
import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime


class Hotel:

    def __init__(self, ventana):

        self.ventana = ventana
        self.ventana.title("Hotel")
        self.ventana.geometry("190x260")
        self.ventana.resizable(False, False)

        self.habitaciones = {}

        # Crear las 10 habitaciones
        for i in range(1, 11):

            precio = 120000 if i <= 5 else 160000

            self.habitaciones[i] = {
                "precio": precio,
                "disponible": True,
                "nombre": "",
                "apellidos": "",
                "documento": "",
                "fecha_ingreso": ""
            }

        self.crear_menu()

    # --------------------------------
    # MENU PRINCIPAL
    # --------------------------------

    def crear_menu(self):

        barra = tk.Menu(self.ventana)

        menu = tk.Menu(barra, tearoff=0)

        menu.add_command(
            label="Consultar habitaciones",
            command=self.consultar_habitaciones
        )

        menu.add_command(
            label="Salida de huéspedes",
            command=self.salida_huespedes
        )

        barra.add_cascade(
            label="Menú",
            menu=menu
        )

        self.ventana.config(menu=barra)

    # --------------------------------
    # CONSULTAR HABITACIONES
    # --------------------------------

    def consultar_habitaciones(self):

        self.ventana_habitaciones = tk.Toplevel(
            self.ventana
        )

        self.ventana_habitaciones.title("Habitaciones")
        self.ventana_habitaciones.geometry("560x190")
        self.ventana_habitaciones.resizable(False, False)

        self.etiquetas = []

        # Mostrar habitaciones en dos filas

        for i in range(1, 11):

            fila = 0 if i <= 5 else 1
            columna = (i - 1) % 5

            marco = tk.Frame(
                self.ventana_habitaciones,
                padx=8,
                pady=8
            )

            marco.grid(
                row=fila,
                column=columna,
                padx=5,
                pady=10
            )

            etiqueta = tk.Label(
                marco,
                text="",
                justify="left",
                width=12,
                anchor="w"
            )

            etiqueta.pack()

            self.etiquetas.append(etiqueta)

        # Seleccionar habitación

        tk.Label(
            self.ventana_habitaciones,
            text="Habitación a reservar:"
        ).grid(
            row=2,
            column=1,
            pady=10
        )

        self.numero_habitacion = tk.IntVar(value=1)

        tk.Spinbox(
            self.ventana_habitaciones,
            from_=1,
            to=10,
            textvariable=self.numero_habitacion,
            width=4
        ).grid(
            row=2,
            column=2
        )

        tk.Button(
            self.ventana_habitaciones,
            text="Aceptar",
            width=10,
            command=self.registrar_ingreso
        ).grid(
            row=2,
            column=3,
            padx=10
        )

        self.actualizar_habitaciones()

    # --------------------------------
    # ACTUALIZAR ESTADO DE HABITACIONES
    # --------------------------------

    def actualizar_habitaciones(self):

        for i in range(1, 11):

            estado = self.habitaciones[i]["disponible"]

            texto = (
                "Disponible"
                if estado
                else "No disponible"
            )

            self.etiquetas[i - 1].config(
                text=f"Habitación {i}\n{texto}"
            )

    # --------------------------------
    # REGISTRAR INGRESO
    # --------------------------------

    def registrar_ingreso(self):

        try:

            numero = self.numero_habitacion.get()

            if numero not in range(1, 11):
                raise ValueError

        except (ValueError, tk.TclError):

            messagebox.showerror(
                "Error",
                "Seleccione una habitación válida."
            )

            return

        if not self.habitaciones[numero]["disponible"]:

            messagebox.showerror(
                "Error",
                "La habitación no está disponible."
            )

            return

        habitacion = self.habitaciones[numero]

        ventana = tk.Toplevel(
            self.ventana_habitaciones
        )

        ventana.title("Ingreso")
        ventana.geometry("320x330")
        ventana.resizable(False, False)

        tk.Label(
            ventana,
            text=f"Habitación: {numero}",
            font=("Arial", 10, "bold")
        ).pack(pady=8)

        # Fecha de ingreso

        tk.Label(
            ventana,
            text="Fecha (aaaa-mm-dd):"
        ).pack()

        fecha = tk.Entry(
            ventana,
            width=22
        )

        fecha.pack(pady=4)

        tk.Label(
            ventana,
            text="Huésped",
            font=("Arial", 10, "bold")
        ).pack(pady=5)

        # Nombre

        tk.Label(
            ventana,
            text="Nombre:"
        ).pack()

        nombre = tk.Entry(
            ventana,
            width=22
        )

        nombre.pack(pady=3)

        # Apellidos

        tk.Label(
            ventana,
            text="Apellidos:"
        ).pack()

        apellidos = tk.Entry(
            ventana,
            width=22
        )

        apellidos.pack(pady=3)

        # Documento

        tk.Label(
            ventana,
            text="Doc. Identidad:"
        ).pack()

        documento = tk.Entry(
            ventana,
            width=22
        )

        documento.pack(pady=3)

        # FUNCION ACEPTAR

        def aceptar():

            f = fecha.get().strip()
            n = nombre.get().strip()
            a = apellidos.get().strip()
            d = documento.get().strip()

            # Validar campos

            if not f or not n or not a or not d:

                messagebox.showerror(
                    "Error",
                    "Todos los campos son obligatorios.",
                    parent=ventana
                )

                return

            # Validar fecha

            try:

                datetime.strptime(
                    f,
                    "%Y-%m-%d"
                )

            except ValueError:

                messagebox.showerror(
                    "Error",
                    "Ingrese la fecha en formato AAAA-MM-DD.",
                    parent=ventana
                )

                return

            # Guardar información del huésped

            habitacion["nombre"] = n
            habitacion["apellidos"] = a
            habitacion["documento"] = d
            habitacion["fecha_ingreso"] = f
            habitacion["disponible"] = False

            messagebox.showinfo(
                "Mensaje",
                "El huésped ha sido registrado",
                parent=ventana
            )

            ventana.destroy()

            self.actualizar_habitaciones()

        # MARCO DE BOTONES

        marco_botones = tk.Frame(ventana)

        marco_botones.pack(pady=15)

        # BOTON ACEPTAR

        tk.Button(
            marco_botones,
            text="Aceptar",
            width=12,
            command=aceptar
        ).pack(
            side="left",
            padx=5
        )

        # BOTON CANCELAR

        tk.Button(
            marco_botones,
            text="Cancelar",
            width=12,
            command=ventana.destroy
        ).pack(
            side="left",
            padx=5
        )

    # --------------------------------
    # SALIDA DE HUESPEDES
    # --------------------------------

    def salida_huespedes(self):

        numero = simpledialog.askinteger(
            "Salida de huéspedes",
            "Ingrese número de habitación",
            parent=self.ventana,
            minvalue=1,
            maxvalue=10
        )

        if numero is None:
            return

        if self.habitaciones[numero]["disponible"]:

            messagebox.showerror(
                "Error",
                "La habitación no está ocupada."
            )

            return

        self.ventana_salida(numero)

    # --------------------------------
    # VENTANA DE SALIDA
    # --------------------------------

    def ventana_salida(self, numero):

        habitacion = self.habitaciones[numero]

        ventana = tk.Toplevel(self.ventana)

        ventana.title("Salida huéspedes")
        ventana.geometry("300x280")
        ventana.resizable(False, False)

        tk.Label(
            ventana,
            text=f"Habitación: {numero}",
            font=("Arial", 10, "bold")
        ).pack(pady=5)

        tk.Label(
            ventana,
            text="Fecha de ingreso: "
            + habitacion["fecha_ingreso"]
        ).pack(pady=3)

        tk.Label(
            ventana,
            text="Fecha de salida (aaaa-mm-dd):"
        ).pack(pady=3)

        fecha_salida = tk.Entry(
            ventana,
            width=22
        )

        fecha_salida.pack(pady=3)

        # FUNCION CALCULAR

        def calcular():

            try:

                ingreso = datetime.strptime(
                    habitacion["fecha_ingreso"],
                    "%Y-%m-%d"
                )

                salida = datetime.strptime(
                    fecha_salida.get().strip(),
                    "%Y-%m-%d"
                )

                if salida <= ingreso:
                    raise ValueError

            except ValueError:

                messagebox.showerror(
                    "Error",
                    "Ingrese una fecha válida posterior a la fecha de ingreso.",
                    parent=ventana
                )

                boton_salida.config(
                    state="disabled"
                )

                return

            # Calcular días y total

            dias = (salida - ingreso).days

            total = dias * habitacion["precio"]

            cantidad.config(
                text=f"Cantidad de días: {dias}"
            )

            valor.config(
                text=f"Total: ${total:.1f}"
            )

            boton_salida.config(
                state="normal"
            )

        tk.Button(
            ventana,
            text="Calcular",
            width=20,
            command=calcular
        ).pack(pady=5)

        # Mostrar cantidad de días

        cantidad = tk.Label(
            ventana,
            text="Cantidad de días:"
        )

        cantidad.pack(pady=3)

        # Mostrar total

        valor = tk.Label(
            ventana,
            text="Total: $"
        )

        valor.pack(pady=3)

        # FUNCION REGISTRAR SALIDA

        def registrar_salida():

            habitacion["disponible"] = True
            habitacion["nombre"] = ""
            habitacion["apellidos"] = ""
            habitacion["documento"] = ""
            habitacion["fecha_ingreso"] = ""

            messagebox.showinfo(
                "Mensaje",
                "La salida ha sido registrada.\n"
                "La habitación está disponible.",
                parent=ventana
            )

            ventana.destroy()

            self.actualizar_habitaciones()

        # BOTON REGISTRAR SALIDA

        boton_salida = tk.Button(
            ventana,
            text="Registrar Salida",
            width=20,
            command=registrar_salida,
            state="disabled"
        )

        boton_salida.pack(pady=10)


# --------------------------------
# EJECUTAR PROGRAMA
# --------------------------------

if __name__ == "__main__":

    ventana = tk.Tk()

    aplicacion = Hotel(ventana)

    ventana.mainloop()
