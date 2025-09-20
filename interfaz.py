import Download_video 
import tkinter as tk
from tkinter import messagebox

def mostrar_info():
    
    url = caja_texto.get("1.0", tk.END).strip()  
    if url:
       
        messagebox.showinfo("Info","Descarga Comenzada")
        video = Download_video.descargar_video(url)
        if video != False:
            messagebox.showinfo("Info","El video se encuentra en la carpeta de instalacion de la aplicación")
            messagebox.showinfo("Info","Utilizar VLC para reproducir")
        else:
            messagebox.showinfo("Info","Error al descargar")
    else:
        messagebox.showwarning("Advertencia", "La caja de texto está vacía.")


# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Descargar Videos")

# Configurar el tamaño mínimo de la ventana y centrar los widgets
ventana.geometry("600x200")  # Tamaño inicial de la ventana
ventana.resizable(False, False)  # Evita que la ventana cambie de tamaño

# Crear etiqueta
etiqueta = tk.Label(ventana, text="Ingrese URL:")
etiqueta.pack(pady=(20, 10))  # Separación superior de 20 px y entre widgets de 10 px

# Crear caja de texto con un borde negro, tamaño reducido y centrado
caja_texto = tk.Text(ventana, height=1, width=60, bd=2, relief="solid")  # Caja con borde sólido
caja_texto.pack(padx=20, pady=10)  # Separación de 20 px con los bordes laterales

# Crear botón para mostrar información, también centrado
boton_mostrar = tk.Button(ventana, text="Descargar", command=mostrar_info)
boton_mostrar.pack(pady=(10, 20))  # Separación superior de 10 px y inferior de 20 px

# Iniciar el bucle de la aplicación
ventana.mainloop()
