import tkinter as tk
from tkinter import messagebox

# --- Funciones de la Lógica Matemática ---
def presionar_boton(valor):
    """Añade el número o símbolo presionado a la pantalla."""
    expresion_actual = pantalla.get()
    pantalla.delete(0, tk.END)
    pantalla.insert(tk.END, expresion_actual + str(valor))

def limpiar_pantalla():
    """Borra todo el contenido de la pantalla."""
    pantalla.delete(0, tk.END)

def borrar_ultimo():
    """Borra el último carácter introducido (Retroceso)."""
    expresion_actual = pantalla.get()
    pantalla.delete(0, tk.END)
    pantalla.insert(tk.END, expresion_actual[:-1])

def calcular_resultado():
    """Evalúa de forma segura la expresión matemática en la pantalla."""
    try:
        expresion = pantalla.get()
        # Evalúa la cadena de texto como operación matemática
        resultado = eval(expresion)
        
        pantalla.delete(0, tk.END)
        pantalla.insert(tk.END, str(resultado))
    except ZeroDivisionError:
        messagebox.showerror("Error", "No se puede dividir entre cero.")
        limpiar_pantalla()
    except Exception:
        messagebox.showerror("Error", "Expresión inválida.")
        limpiar_pantalla()

# --- Configuración de la Ventana Principal ---
ventana = tk.Tk()
ventana.title("Calculadora")
ventana.geometry("350x450")
ventana.config(bg="#202020") 
ventana.resizable(False, False) # Mantiene las dimensiones fijas para evitar distorsiones

# --- Pantalla de Visualización (Entry) ---
pantalla = tk.Entry(ventana, font=("Arial", 24), bg="#202020", fg="#ffffff", 
                    bd=0, justify="right", insertbackground="white")
pantalla.pack(fill="both", ipadx=8, ipady=20, padx=10, pady=10)

# --- Contenedor de Botones (Frame con Grid) ---
contenedor_botones = tk.Frame(ventana, bg="#202020")
contenedor_botones.pack(fill="both", expand=True, padx=5, pady=5)

# Matriz de botones: (Texto, Fila, Columna, Color de Fondo)
botones = [
    ('C', 0, 0, '#3b3b3b'), ('⌫', 0, 1, '#3b3b3b'), ('/', 0, 2, '#3b3b3b'), ('*', 0, 3, '#f39c12'),
    ('7', 1, 0, '#2d2d2d'), ('8', 1, 1, '#2d2d2d'), ('9', 1, 2, '#2d2d2d'), ('-', 1, 3, '#f39c12'),
    ('4', 2, 0, '#2d2d2d'), ('5', 2, 1, '#2d2d2d'), ('6', 2, 2, '#2d2d2d'), ('+', 2, 3, '#f39c12'),
    ('1', 3, 0, '#2d2d2d'), ('2', 3, 1, '#2d2d2d'), ('3', 3, 2, '#2d2d2d'), ('=', 3, 3, '#27ae60'),
    ('0', 4, 0, '#2d2d2d'), ('.', 4, 2, '#2d2d2d')
]

# Configuración elástica de las filas y columnas para que llenen el espacio equitativamente
for i in range(5):
    contenedor_botones.rowconfigure(i, weight=1)
for j in range(4):
    contenedor_botones.columnconfigure(j, weight=1)

# --- Creación y Distribución Estructural de los Botones ---
for (texto, fila, col, color) in botones:
    # Asignar la función correspondiente según el botón
    if texto == 'C':
        comando = limpiar_pantalla
    elif texto == '⌫':
        comando = borrar_ultimo
    elif texto == '=':
        comando = calcular_resultado
    else:
        # El parámetro por defecto 'x=texto' congela el valor correcto en cada iteración del bucle
        comando = lambda x=texto: presionar_boton(x)

    # Crear el objeto Botón con estilos
    btn = tk.Button(contenedor_botones, text=texto, font=("Arial", 14, "bold"),
                    bg=color, fg="#ffffff", activebackground="#555555", activeforeground="#ffffff",
                    bd=0, relief="flat", command=comando)
    
    # Reglas especiales de espaciado y proporciones
    if texto == '=':
        # El '=' se expande hacia abajo ocupando 2 filas (Fila 3 y Fila 4)
        btn.grid(row=fila, column=col, rowspan=2, sticky="nsew", padx=2, pady=2)
    elif texto == '0':
        # El '0' se expande hacia la derecha ocupando 2 columnas (Columna 0 y Columna 1)
        btn.grid(row=fila, column=col, columnspan=2, sticky="nsew", padx=2, pady=2)
    else:
        # Distribución estándar para el resto de botones individuales
        btn.grid(row=fila, column=col, sticky="nsew", padx=2, pady=2)

# Ejecutar la aplicación
ventana.mainloop()