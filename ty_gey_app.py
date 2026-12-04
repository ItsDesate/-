import tkinter as tk
from tkinter import messagebox

# Окно приложения
root = tk.Tk()
root.title("Очень важный вопрос")
root.geometry("440x260")
root.resizable(False, False)
root.configure(bg="#171923")

# Заголовок
title = tk.Label(
    root,
    text="Ты гей?",
    font=("Segoe UI", 25, "bold"),
    fg="white",
    bg="#171923"
)
title.pack(pady=(35, 28))

# Контейнер для кнопок
buttons = tk.Frame(root, bg="#171923")
buttons.pack()

def answer_yes():
    messagebox.showinfo("Ответ принят", "Так и запишем 😎")

yes_button = tk.Button(
    buttons,
    text="Да",
    command=answer_yes,
    font=("Segoe UI", 13, "bold"),
    fg="white",
    bg="#7c3aed",
    activebackground="#6d28d9",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    width=12,
    height=2
)
yes_button.grid(row=0, column=0, padx=10)

# Кнопка «Нет» специально отключена — нажать её нельзя.
no_button = tk.Button(
    buttons,
    text="Нет",
    state="disabled",
    font=("Segoe UI", 13, "bold"),
    disabledforeground="#d1d5db",
    bg="#3b3f4b",
    relief="flat",
    width=12,
    height=2
)
no_button.grid(row=0, column=1, padx=10)

hint = tk.Label(
    root,
    text="Другого ответа не предусмотрено 🙂",
    font=("Segoe UI", 10),
    fg="#a5a9b8",
    bg="#171923"
)
hint.pack(pady=22)

root.mainloop()
