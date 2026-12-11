
import tkinter as tk
from tkinter import ttk


class MainWindow:

    def __init__(self, root):

        self.root = root

        # Настройки главного окна
        self.root.title("Бюро странных заказов")
        self.root.geometry("1000x650")
        self.root.minsize(800, 550)

        title = tk.Label(
            root,
            text="БЮРО СТРАННЫХ ЗАКАЗОВ",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=20)

        subtitle = tk.Label(
            root,
            text="Создание необычных афиш",
            font=("Arial", 14)
        )
        subtitle.pack(pady=5)

        request_label = tk.Label(
            root,
            text="Заявка клиента:",
            font=("Arial", 12, "bold")
        )
        request_label.pack(pady=10)

        self.request_text = tk.Text(
            root,
            width=70,
            height=8,
            font=("Arial", 12)
        )
        self.request_text.pack(pady=10)

        editor_button = ttk.Button(
            root,
            text="Открыть редактор афиши",
            command=self.open_editor
        )
        editor_button.pack(pady=20)

    def open_editor(self):
        print("Открываем редактор афиши")


if __name__ == "__main__":

    root = tk.Tk()

    app = MainWindow(root)

    root.mainloop()
