import random
import tkinter as tk
from tkinter import simpledialog, messagebox, scrolledtext

def read_names(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def create_groups(names, group_size, shuffle_times=1):
    shuffles_text = ""
    for i in range(shuffle_times):
        random.shuffle(names)
        shuffles_text += f"Shuffle {i + 1}:\n" + ", ".join(names) + "\n\n"
    groups = [names[i:i + group_size] for i in range(0, len(names), group_size)]
    return groups, shuffles_text

def show_groups_gui(groups, shuffle_log):
    # Crear ventana principal
    window = tk.Tk()
    window.title("Group Results")

   
    window.geometry("700x500")  # ancho x alto en píxeles
    window.resizable(True, True)

    # Crear widget de texto con scroll vertical
    text_area = scrolledtext.ScrolledText(window, wrap=tk.WORD, font=("Arial", 11))
    text_area.pack(expand=True, fill='both')

    # Construir texto
    result = shuffle_log + "\nFinal Groups:\n\n"
    for i, group in enumerate(groups, 1):
        result += f"Group {i}:\n"
        for name in group:
            result += f" - {name}\n"
        result += "\n"

    # Insertar texto en widget
    text_area.insert(tk.END, result)
    text_area.config(state=tk.DISABLED)  # Solo lectura

    window.mainloop()

if __name__ == "__main__":
    filename = "students5to.txt"  
    group_size = 3

    root = tk.Tk()
    root.withdraw()

    shuffle_times = simpledialog.askinteger("Shuffle Times", "How many times do you want to shuffle the names?")
    if shuffle_times is None:
        messagebox.showinfo("Cancelled", "Operation cancelled.")
    else:
        names = read_names(filename)
        groups, shuffle_log = create_groups(names, group_size, shuffle_times)
        show_groups_gui(groups, shuffle_log)
