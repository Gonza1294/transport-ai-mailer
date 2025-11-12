import tkinter as tk
from tkinter import scrolledtext, messagebox
from tkinter import ttk
from main import formatMessageOpenAI, determinar_tipo_transporte

# Función para ejecutar el programa principal con el mensaje ingresado
def ejecutar_programa():
    mensaje = texto_entrada.get("1.0", tk.END).strip()
    if mensaje:
        datos = formatMessageOpenAI(mensaje)
        print(f"DATOS:: {datos}")
        determinar_tipo_transporte(datos)
        messagebox.showinfo("Proceso completado", "El mensaje fue procesado correctamente.")

# Crear la ventana principal
root = tk.Tk()
root.title("Creacion de peticion de presupuesto")
root.geometry("500x400")  # Tamaño inicial de la ventana

# Estilo moderno usando ttk
style = ttk.Style()
style.configure('TFrame', background='#f0f0f0')  # Color de fondo del marco
style.configure('TButton', background='#0078d7', foreground='white', font=('Arial', 12, 'bold'))  # Estilo de los botones
style.configure('TLabel', font=('Arial', 12))  # Estilo de las etiquetas

# Crear un marco para organizar los widgets
frame = ttk.Frame(root)
frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

# Etiqueta de instrucciones
ttk.Label(frame, text="Pega aquí el mensaje del cliente:", style='TLabel').pack(pady=10, anchor=tk.W)

# Cuadro de texto con desplazamiento para pegar el mensaje
texto_entrada = scrolledtext.ScrolledText(frame, width=60, height=10, wrap=tk.WORD)
texto_entrada.pack(pady=10, fill=tk.BOTH, expand=True)
texto_entrada.configure(font=('Arial', 12))  # Configurar la fuente del scrolledtext

# Botón para ejecutar el programa principal
btn_ejecutar = ttk.Button(frame, text="Ejecutar petición", command=ejecutar_programa)
btn_ejecutar.pack(pady=10)

# Establecer un color de fondo más claro para el botón y cambiar el color del texto a negro para mayor contraste
style.configure('BotonLegible.TButton', background='#3498db', foreground='black')
btn_ejecutar.configure(style='BotonLegible.TButton')

# Ejecutar el bucle principal de la interfaz gráfica
root.mainloop()