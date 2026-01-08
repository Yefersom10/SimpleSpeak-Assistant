
import tkinter as tk
from tkinter import simpledialog, messagebox
import datetime
import pyttsx3


engine = pyttsx3.init()

def hablar(texto):
    engine.say(texto)
    engine.runAndWait()

def decir_hora():
    ahora = datetime.datetime.now()
    hora = ahora.strftime("%H:%M")

    texto = f"La hora es {hora}"
    hablar(texto)
    messagebox.showinfo("Hora actual", texto)

def decir_dia_mes():
    ahora = datetime.datetime.now()
    dia = ahora.strftime("%d")
    mes = ahora.strftime("%m")
    texto = f"Hoy es {dia} de {mes}"
    hablar(texto)
    messagebox.showinfo("Fecha actual", texto)

def salir():
    hablar("Hasta luego, cerrando el asistente..")
    root.destroy()

def comando_personalizado(comando):
    
    comando = simpledialog.askstring("Comando personalizado", "Escribe el comando que deseas ejecutar:")    
    if comando:
        comando = comando.lower()
        if "hora" in comando:
            decir_hora()
        elif "fecha" in comando or "día" in comando or "mes" in comando:
            decir_dia_mes()
        elif "apagar" in comando or "salir" in comando:
            salir()
        else:
            hablar("No reconozco ese comando.")
            messagebox.showerror("Error", "Comando no reconocido.")

root = tk.Tk()
root.title("Asistnete Visual")
root.geometry("300x200")

tk.Label(root, text="Asistente Virtual", font=("Arial", 14)).pack(pady=10)

tk.Button(root, text="Decir Hora", command=decir_hora).pack(pady=5)
tk.Button(root, text="Decir Día y Mes", command=decir_dia_mes).pack(pady=5)
tk.Button(root, text="Comando Personalizado", command=comando_personalizado).pack(pady=5)
tk.Button(root, text="Salir", command=salir, bg="red", fg="white").pack(pady=10)

root.mainloop()