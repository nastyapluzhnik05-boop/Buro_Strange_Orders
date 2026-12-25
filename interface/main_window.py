import tkinter as tk
from tkinter import font, messagebox

class MainWindow:

<<<<<<< HEAD
    def __init__(self, root, on_open_chat=None):

        self.root = root
        self.on_open_chat = on_open_chat
=======
    def __init__(self, root, controller=None):
        self.root = root
        self.controller = controller
>>>>>>> a7714732d58e551beca9c39163f8f74f553cc050

        self.root.title("Бюро странных заказов")
        self.root.geometry("1000x700")
        self.root.minsize(850, 650)
        self.root.configure(bg="#171A23")

        self.main_frame = tk.Frame(
            root,
            bg="#171A23"
        )
        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=55,
            pady=30
        )

        tk.Label(
            self.main_frame,
            text="✦   BUREAU OF STRANGE ORDERS   ✦",
            font=("Arial", 10, "bold"),
            fg="#E7C77A",
            bg="#171A23"
        ).pack(pady=(15, 20))

        tk.Label(
            self.main_frame,
            text="БЮРО СТРАННЫХ ЗАКАЗОВ",
            font=("Arial", 27, "bold"),
            fg="#F4F0E8",
            bg="#171A23"
        ).pack(pady=10)

        tk.Label(
            self.main_frame,
            text="Создай афишу, которую невозможно забыть",
            font=("Arial", 13),
            fg="#B9BBC5",
            bg="#171A23"
        ).pack(pady=(5, 35))

        tk.Label(
            self.main_frame,
            text="ВАША ЗАЯВКА",
            font=("Arial", 11, "bold"),
            fg="#E7C77A",
            bg="#171A23"
        ).pack(anchor="w", padx=65, pady=(0, 12))

        self.input_canvas = tk.Canvas(
            self.main_frame,
            width=760,
            height=205,
            bg="#171A23",
            highlightthickness=0
        )

        self.input_canvas.pack()

        self.draw_rounded_rectangle(
            self.input_canvas,
            2, 2, 758, 203,
            22,
            fill="#F4F0E8"
        )

        self.request_text = tk.Text(
            self.input_canvas,
            width=80,
            height=9,
            font=("Arial", 12),
            bg="#F4F0E8",
            fg="#252936",
            insertbackground="#252936",
            relief="flat",
            borderwidth=0,
            wrap="word",
            padx=10,
            pady=10
        )

        self.input_canvas.create_window(
            18, 12,
            anchor="nw",
            width=724,
            height=180,
            window=self.request_text
        )

        tk.Label(
            self.main_frame,
            text="Расскажите, какую необычную афишу вы хотите получить...",
            font=("Arial", 9, "italic"),
            fg="#858997",
            bg="#171A23"
        ).pack(pady=12)

        self.create_rounded_button(
            text="✦   ОБСУДИТЬ МОЮ ЗАЯВКУ   ✦",
            command=self.open_chat
        )

        tk.Label(
            self.main_frame,
            text="ВАША ИДЕЯ - НАША РАБОТА",
            font=("Arial", 9, "bold"),
            fg="#777C8B",
            bg="#171A23"
        ).pack(pady=30)


    def draw_rounded_rectangle(
        self, canvas, x1, y1, x2, y2,
        radius, **kwargs
    ):

        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1
        ]

        return canvas.create_polygon(
            points,
            smooth=True,
            splinesteps=24,
            **kwargs
        )


    def create_rounded_button(self, text, command):

        button_canvas = tk.Canvas(
            self.main_frame,
            width=350,
            height=58,
            bg="#171A23",
            highlightthickness=0,
            cursor="hand2"
        )

        button_canvas.pack(pady=18)

        background = self.draw_rounded_rectangle(
            button_canvas,
            2, 2, 348, 56,
            18,
            fill="#E7C77A",
            outline=""
        )

        label = button_canvas.create_text(
            175, 29,
            text=text,
            font=("Arial", 10, "bold"),
            fill="#252936"
        )

        def on_enter(event):

            button_canvas.itemconfig(
                background,
                fill="#F1D99C"
            )

        def on_leave(event):

            button_canvas.itemconfig(
                background,
                fill="#E7C77A"
            )

        def on_click(event):

            command()

        button_canvas.bind("<Enter>", on_enter)
        button_canvas.bind("<Leave>", on_leave)
        button_canvas.bind("<Button-1>", on_click)

    def open_chat(self):

    # Получаем текст из поля заявки
        request = self.request_text.get(
            "1.0",
            "end-1c"
        ).strip()

    # Проверяем, написал ли пользователь что-нибудь
        if not request:

            messagebox.showwarning(
                "Бюро странных заказов",
                "Пожалуйста, сначала напишите вашу заявку!"
            )

            return

<<<<<<< HEAD
         # Передаём заявку главному управляющему модулю
        if self.on_open_chat:
            self.on_open_chat(request)

        else:
            messagebox.showerror(
                "Ошибка",
                "Не удалось открыть помощника бюро."
            )

    # Открываем чат и передаём первоначальное сообщение
        ChatWindow(self.root, request)

=======
        if self.controller:
            self.controller.open_chat(request)
        else:
            messagebox.showerror(
                "Ошибка",
                "Не удалось подключить главный контроллер."
            )
>>>>>>> a7714732d58e551beca9c39163f8f74f553cc050

if __name__ == "__main__":

    root = tk.Tk()

    app = MainWindow(root)

    root.mainloop()
