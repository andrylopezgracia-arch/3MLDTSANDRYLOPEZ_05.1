import tkinter as tk
from tkinter import messagebox
import re
from datetime import datetime

# ─────────────────────────────────────────────
#  VALIDACIONES
# ─────────────────────────────────────────────
def EnteroValido(valor, campo="Valor"):
    """Valida que el valor sea un entero positivo."""
    try:
        n = int(valor)
        if n <= 0:
            raise ValueError
        return True
    except ValueError:
        messagebox.showerror("Error de Validación", f"'{campo}' debe ser un número entero positivo.\nEjemplo: 25")
        return False

def DecimalValido(valor, campo="Valor"):
    """Valida que el valor sea un número decimal positivo."""
    try:
        n = float(valor)
        if n <= 0:
            raise ValueError
        return True
    except ValueError:
        messagebox.showerror("Error de Validación", f"'{campo}' debe ser un número decimal positivo.\nEjemplo: 1.75")
        return False

def TelefonoValido(valor):
    """Valida que el teléfono tenga exactamente 10 dígitos."""
    if not valor.isdigit():
        messagebox.showerror("Error de Validación", "El teléfono solo debe contener dígitos (0-9).")
        return False
    if len(valor) != 10:
        messagebox.showerror("Error de Validación", f"El teléfono debe tener exactamente 10 dígitos.\nActualmente tiene {len(valor)}.")
        return False
    return True

def TextoValido(valor, campo="Campo"):
    """Valida que el valor solo contenga letras y espacios."""
    if not valor.strip():
        messagebox.showerror("Error de Validación", f"'{campo}' no puede estar vacío.")
        return False
    if not bool(re.match(r"^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]+$", valor)):
        messagebox.showerror("Error de Validación", f"'{campo}' solo debe contener letras y espacios.")
        return False
    return True

def GeneroValido(valor):
    """Valida que se haya seleccionado un género."""
    if valor == 0:
        messagebox.showerror("Error de Validación", "Por favor seleccione un género.")
        return False
    return True

def validar_todo():
    """Ejecuta todas las validaciones y retorna True si todo es correcto."""
    campos = {
        "Nombre"  : (tbNombre.get(),    lambda v: TextoValido(v, "Nombre")),
        "Apellidos": (tbApellidos.get(), lambda v: TextoValido(v, "Apellidos")),
        "Edad"    : (tbEdad.get(),       lambda v: EnteroValido(v, "Edad")),
        "Estatura": (tbEstatura.get(),   lambda v: DecimalValido(v, "Estatura")),
        "Teléfono": (tbTelefono.get(),   TelefonoValido),
        "Género"  : (rbSeleccionGenero.get(), GeneroValido),
    }
    for nombre, (valor, fn) in campos.items():
        if not fn(valor):
            return False
    return True

# ─────────────────────────────────────────────
#  FUNCIONES PRINCIPALES
# ─────────────────────────────────────────────
def borrar():
    """Limpia todos los campos del formulario."""
    for widget in [tbNombre, tbApellidos, tbEdad, tbTelefono, tbEstatura]:
        widget.delete(0, tk.END)
        widget.config(bg="white")
    rbSeleccionGenero.set(0)
    lbEstado.config(text="Formulario limpio.", fg="gray")

def guardar():
    """Valida y guarda los datos en el archivo TXT."""
    if not validar_todo():
        lbEstado.config(text="❌ Corrija los errores antes de guardar.", fg="red")
        return

    genero_map = {1: "Masculino", 2: "Femenino", 3: "No Definido"}
    genero = genero_map.get(rbSeleccionGenero.get(), "")

    datos = {
        "Nombre"   : tbNombre.get().strip().title(),
        "Apellidos": tbApellidos.get().strip().title(),
        "Edad"     : tbEdad.get().strip(),
        "Teléfono" : tbTelefono.get().strip(),
        "Estatura" : f"{float(tbEstatura.get()):.2f} m",
        "Género"   : genero,
        "Fecha"    : datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
    }

    linea = "\n".join(f"  {k:<10}: {v}" for k, v in datos.items())
    separador = "─" * 40

    nombre_archivo = "Datos3M_13Feb26.txt"
    with open(nombre_archivo, "a", encoding="utf-8") as archivo:
        archivo.write(f"{separador}\n{linea}\n{separador}\n\n")

    resumen = "\n".join(f"{k}: {v}" for k, v in datos.items())
    messagebox.showinfo("✅ Datos Guardados", f"Registro guardado correctamente en '{nombre_archivo}':\n\n{resumen}")
    lbEstado.config(text=f"✅ Registro de {datos['Nombre']} guardado.", fg="green")
    borrar()

# ─────────────────────────────────────────────
#  INTERFAZ GRÁFICA
# ─────────────────────────────────────────────
COLOR_BG      = "#FFF0F5"   # rosa claro
COLOR_HEADER  = "#C2185B"   # rosa oscuro
COLOR_BTN_G   = "#E91E8C"   # guardar
COLOR_BTN_B   = "#9E9E9E"   # borrar
COLOR_WHITE   = "#FFFFFF"
FONT_LABEL    = ("Segoe UI", 11, "bold")
FONT_ENTRY    = ("Segoe UI", 11)
FONT_TITLE    = ("Segoe UI", 13, "bold")

ventana = tk.Tk()
ventana.configure(bg=COLOR_BG)
ventana.geometry("400x620")
ventana.resizable(False, False)
ventana.title("Formulario de Registro — Actividad 04")

# Encabezado
header = tk.Frame(ventana, bg=COLOR_HEADER, pady=12)
header.pack(fill="x")
tk.Label(header, text="  Registro de Datos", font=FONT_TITLE,
         bg=COLOR_HEADER, fg="white").pack()

# Función auxiliar para crear filas de etiqueta + entrada
def campo(parent, texto, width=30, show=None):
    frame = tk.Frame(parent, bg=COLOR_BG)
    frame.pack(fill="x", padx=24, pady=4)
    tk.Label(frame, text=texto, font=FONT_LABEL, bg=COLOR_BG, width=10, anchor="w").pack(side="left")
    entry = tk.Entry(frame, width=width, font=FONT_ENTRY, justify="left",
                     relief="solid", bd=1, show=show or "")
    entry.pack(side="left", ipady=4)
    return entry

cuerpo = tk.Frame(ventana, bg=COLOR_BG)
cuerpo.pack(fill="both", expand=True, pady=8)

tbNombre    = campo(cuerpo, "Nombre :")
tbApellidos = campo(cuerpo, "Apellidos :")
tbEdad      = campo(cuerpo, "Edad :", width=8)
tbEstatura  = campo(cuerpo, "Estatura :", width=10)
tbTelefono  = campo(cuerpo, "Teléfono :", width=14)

# Sugerencias de formato
tk.Label(cuerpo, text="  Estatura en metros  |  Teléfono: 10 dígitos",
         font=("Segoe UI", 8), bg=COLOR_BG, fg="gray").pack(anchor="w", padx=24)

# Género
rbSeleccionGenero = tk.IntVar()
gbGenero = tk.LabelFrame(cuerpo, text=" Género ", font=FONT_LABEL,
                         bg=COLOR_BG, fg=COLOR_HEADER, padx=10, pady=6, bd=1, relief="solid")
gbGenero.pack(padx=24, pady=10, fill="x")
for col, (txt, val) in enumerate([("Masculino", 1), ("Femenino", 2), ("No Definido", 3)], start=1):
    tk.Radiobutton(gbGenero, text=txt, value=val, variable=rbSeleccionGenero,
                   font=("Segoe UI", 10), bg=COLOR_BG, activebackground=COLOR_BG,
                   fg="#333").grid(row=0, column=col-1, padx=8)

# Botones
gbBotones = tk.Frame(cuerpo, bg=COLOR_BG)
gbBotones.pack(pady=6)

tk.Button(gbBotones, text=" Borrar", width=12, font=FONT_LABEL,
          bg=COLOR_BTN_B, fg="white", relief="flat", cursor="hand2",
          activebackground="#757575", command=borrar).grid(row=0, column=0, padx=8, ipady=6)

tk.Button(gbBotones, text=" Guardar", width=12, font=FONT_LABEL,
          bg=COLOR_BTN_G, fg="white", relief="flat", cursor="hand2",
          activebackground="#AD1457", command=guardar).grid(row=0, column=1, padx=8, ipady=6)

# Barra de estado
lbEstado = tk.Label(ventana, text="Complete el formulario y presione Guardar.",
                    font=("Segoe UI", 9), bg="#FCE4EC", fg="gray", pady=6)
lbEstado.pack(fill="x", side="bottom")

ventana.mainloop()

