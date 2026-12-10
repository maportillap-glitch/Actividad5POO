import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter import font as tkfont

CARGOS = ["Directivo", "Estratégico", "Operativo"]
NOMBRE_ARCHIVO = "Nómina.txt"

class Empleado:
    def __init__(self, nombre, apellidos, cargo, genero, salario_dia,
                 dias_trabajados, otros_ingresos, pagos_salud, aporte_pensiones):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.genero = genero
        self.salario_dia = salario_dia
        self.dias_trabajados = dias_trabajados
        self.otros_ingresos = otros_ingresos
        self.pagos_salud = pagos_salud
        self.aporte_pensiones = aporte_pensiones

    def sueldo_mensual(self):
        return (self.dias_trabajados * self.salario_dia
                + self.otros_ingresos
                - self.pagos_salud
                - self.aporte_pensiones)


def total_nomina(empleados):
    """Suma de los salarios mensuales de todos los empleados."""
    return sum(e.sueldo_mensual() for e in empleados)


def dinero(valor):
    return f"{valor:,.2f}"


def generar_texto(empleados):
    """Contenido del archivo de texto con los datos de cada empleado y el total."""
    lineas = ["NÓMINA DE EMPLEADOS", "=" * 40, ""]
    for i, e in enumerate(empleados, start=1):
        lineas += [
            f"Empleado {i}",
            f"  Nombre:             {e.nombre}",
            f"  Apellidos:          {e.apellidos}",
            f"  Cargo:              {e.cargo}",
            f"  Género:             {e.genero}",
            f"  Salario por día:    {dinero(e.salario_dia)}",
            f"  Días trabajados:    {e.dias_trabajados}",
            f"  Otros ingresos:     {dinero(e.otros_ingresos)}",
            f"  Pagos por salud:    {dinero(e.pagos_salud)}",
            f"  Aporte pensiones:   {dinero(e.aporte_pensiones)}",
            f"  Sueldo mensual:     {dinero(e.sueldo_mensual())}",
            "",
        ]
    lineas += ["=" * 40, f"TOTAL DE LA NÓMINA: {dinero(total_nomina(empleados))}", ""]
    return "\n".join(lineas)

# Ventana: agregar empleado

class VentanaAgregar(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.title("Agregar Empleado")
        self.resizable(False, False)
        self.transient(app)

        negrita = tkfont.nametofont("TkDefaultFont").copy()
        negrita.configure(weight="bold")
        self._negrita = negrita  

        self.var_nombre = tk.StringVar()
        self.var_apellidos = tk.StringVar()
        self.var_cargo = tk.StringVar(value=CARGOS[0])
        self.var_genero = tk.StringVar(value="Masculino")
        self.var_salario = tk.StringVar()
        self.var_dias = tk.StringVar(value="30")
        self.var_otros = tk.StringVar(value="0")
        self.var_salud = tk.StringVar(value="0")
        self.var_pensiones = tk.StringVar(value="0")

        marco = tk.Frame(self, padx=22, pady=16)
        marco.pack()

        def etiqueta(fila, texto):
            tk.Label(marco, text=texto, font=negrita, anchor="w").grid(
                row=fila, column=0, sticky="w", pady=5, padx=(0, 10))

        etiqueta(0, "Nombre:")
        tk.Entry(marco, textvariable=self.var_nombre, width=14).grid(row=0, column=1, sticky="w")

        etiqueta(1, "Apellidos:")
        tk.Entry(marco, textvariable=self.var_apellidos, width=14).grid(row=1, column=1, sticky="w")

        etiqueta(2, "Cargo:")  
        ttk.Combobox(marco, textvariable=self.var_cargo, values=CARGOS, state="readonly",
                     width=12).grid(row=2, column=1, sticky="w")

        etiqueta(3, "Género:")  
        marco_genero = tk.Frame(marco)
        marco_genero.grid(row=3, column=1, sticky="w")
        tk.Radiobutton(marco_genero, text="Masculino", variable=self.var_genero,
                       value="Masculino").pack(anchor="w")
        tk.Radiobutton(marco_genero, text="Femenino", variable=self.var_genero,
                       value="Femenino").pack(anchor="w")

        etiqueta(4, "Salario por día:")
        tk.Entry(marco, textvariable=self.var_salario, width=14).grid(row=4, column=1, sticky="w")

        etiqueta(5, "Días trabajados al mes:") 
        tk.Spinbox(marco, from_=1, to=31, textvariable=self.var_dias, width=5,
                   wrap=False).grid(row=5, column=1, sticky="w")

        etiqueta(6, "Otros ingresos:")
        tk.Entry(marco, textvariable=self.var_otros, width=14).grid(row=6, column=1, sticky="w")

        etiqueta(7, "Pagos por salud:")
        tk.Entry(marco, textvariable=self.var_salud, width=14).grid(row=7, column=1, sticky="w")

        etiqueta(8, "Aportes pensiones:")
        tk.Entry(marco, textvariable=self.var_pensiones, width=14).grid(row=8, column=1, sticky="w")

        botones = tk.Frame(marco)
        botones.grid(row=9, column=0, columnspan=2, pady=(14, 0), sticky="ew")
        botones.columnconfigure((0, 1), weight=1, uniform="b")
        tk.Button(botones, text="Agregar", command=self.agregar).grid(
            row=0, column=0, sticky="ew", padx=(0, 6))
        tk.Button(botones, text="Borrar", command=self.borrar).grid(
            row=0, column=1, sticky="ew", padx=(6, 0))

    @staticmethod
    def _numero(texto, campo):
        try:
            valor = float(texto.strip().replace(",", "."))
        except ValueError:
            raise ValueError(f"{campo} debe ser un número")
        if valor < 0:
            raise ValueError(f"{campo} no puede ser negativo")
        return valor

    def agregar(self):
        nombre = self.var_nombre.get().strip()
        apellidos = self.var_apellidos.get().strip()
        try:
            if not nombre:
                raise ValueError("Ingrese el nombre")
            if not apellidos:
                raise ValueError("Ingrese los apellidos")
            salario = self._numero(self.var_salario.get(), "El salario por día")
            try:
                dias = int(self.var_dias.get())
            except ValueError:
                raise ValueError("Los días trabajados deben ser un número entero")
            if not 1 <= dias <= 31:
                raise ValueError("Los días trabajados deben estar entre 1 y 31")
            otros = self._numero(self.var_otros.get(), "Otros ingresos")
            salud = self._numero(self.var_salud.get(), "Pagos por salud")
            pensiones = self._numero(self.var_pensiones.get(), "El aporte a pensiones")
        except ValueError as e:
            messagebox.showerror("Datos no válidos", str(e), parent=self)
            return

        self.app.empleados.append(Empleado(
            nombre, apellidos, self.var_cargo.get(), self.var_genero.get(),
            salario, dias, otros, salud, pensiones))
        messagebox.showinfo("Empleado agregado",
                            f"{nombre} {apellidos} fue agregado correctamente.", parent=self)
        self.borrar()

    def borrar(self):
        """Deja el formulario en blanco para ingresar otro empleado."""
        for v in (self.var_nombre, self.var_apellidos, self.var_salario):
            v.set("")
        self.var_cargo.set(CARGOS[0])
        self.var_genero.set("Masculino")
        self.var_dias.set("30")
        for v in (self.var_otros, self.var_salud, self.var_pensiones):
            v.set("0")

# Ventana: calcular nómina

class VentanaNomina(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app)
        self.title("Nómina de la empresa")
        self.geometry("620x380")
        self.transient(app)

        marco = ttk.Frame(self, padding=12)
        marco.pack(fill="both", expand=True)

        columnas = ("nombres", "apellidos", "sueldo")
        tabla = ttk.Treeview(marco, columns=columnas, show="headings")
        tabla.heading("nombres", text="Nombres")
        tabla.heading("apellidos", text="Apellidos")
        tabla.heading("sueldo", text="Sueldo mensual")
        tabla.column("nombres", width=190)
        tabla.column("apellidos", width=190)
        tabla.column("sueldo", width=150, anchor="e")

        barra = ttk.Scrollbar(marco, orient="vertical", command=tabla.yview)
        tabla.configure(yscrollcommand=barra.set)
        tabla.grid(row=0, column=0, sticky="nsew")
        barra.grid(row=0, column=1, sticky="ns")
        marco.rowconfigure(0, weight=1)
        marco.columnconfigure(0, weight=1)

        for e in app.empleados:
            tabla.insert("", "end", values=(e.nombre, e.apellidos, dinero(e.sueldo_mensual())))

        ttk.Separator(marco).grid(row=1, column=0, columnspan=2, sticky="ew", pady=8)
        ttk.Label(marco, text=f"Total de la nómina de la empresa:  {dinero(total_nomina(app.empleados))}",
                  font=("TkDefaultFont", 11, "bold")).grid(row=2, column=0, columnspan=2, sticky="e")


# Ventana principal

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Nómina")
        self.geometry("260x320")
        self.empleados = []

        barra = tk.Menu(self, tearoff=False)
        menu = tk.Menu(barra, tearoff=False)
        menu.add_command(label="Agregar empleado", command=self.abrir_agregar)
        menu.add_command(label="Calcular nómina", command=self.abrir_nomina)
        menu.add_separator()
        menu.add_command(label="Guardar archivo", command=self.guardar_archivo)
        barra.add_cascade(label="Menú", menu=menu)
        self.config(menu=barra)

    def abrir_agregar(self):
        VentanaAgregar(self)

    def _hay_empleados(self):
        if not self.empleados:
            messagebox.showwarning("Sin empleados", "Primero agregue al menos un empleado.", parent=self)
            return False
        return True

    def abrir_nomina(self):
        if self._hay_empleados():
            VentanaNomina(self)

    def guardar_archivo(self):
        if not self._hay_empleados():
            return
        carpeta = filedialog.askdirectory(parent=self, title="Seleccione la carpeta donde guardar el archivo")
        if not carpeta:
            return
        ruta = os.path.join(carpeta, NOMBRE_ARCHIVO)
        try:
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(generar_texto(self.empleados))
        except OSError as e:
            messagebox.showerror("Error al guardar", f"No se pudo crear el archivo:\n{e}", parent=self)
            return
        messagebox.showinfo("Archivo guardado", f"Se generó el archivo:\n{ruta}", parent=self)


if __name__ == "__main__":
    App().mainloop()