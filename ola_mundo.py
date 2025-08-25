# hello_world_large.py

import tkinter as tk  # Importa o módulo Tkinter

# Cria a janela principal
root = tk.Tk()
root.title("Aplicativo Hello World")
root.geometry("800x600")  # Define o tamanho da janela

# Adiciona um rótulo com a mensagem
label = tk.Label(root, text="Olá, mundo!", font=("Arial", 24))
label.pack(pady=20)

# Executa o aplicativo
root.mainloop()
