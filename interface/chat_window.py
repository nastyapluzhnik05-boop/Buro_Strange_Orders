
import tkinter as tk


class ChatWindow:

    def __init__(self, root, initial_message):

        self.root = root

        # Создаём отдельное окно
        self.window = tk.Toplevel(root)

        self.window.title(
            "Бюро странных заказов — Чат"
        )

        self.window.geometry("700x600")
        self.window.configure(bg="#171A23")

        # Заголовок окна
        tk.Label(
            self.window,
            text="ПОМОЩНИК БЮРО",
            font=("Arial", 18, "bold"),
            fg="#E7C77A",
            bg="#171A23"
        ).pack(pady=20)

        # Область сообщений
        self.chat_area = tk.Text(
            self.window,
            bg="#20232D",
            fg="white",
            font=("Arial", 12),
            wrap="word",
            state="disabled"
        )

        self.chat_area.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Показываем первоначальную заявку
        self.add_message(
            "Вы",
            initial_message
        )

        # Временный ответ помощника
        self.add_message(
            "Помощник",
            "Здравствуйте! Расскажите подробнее о вашем мероприятии."
        )

    # Функция добавления сообщения
    def add_message(self, sender, message):

        self.chat_area.config(
            state="normal"
        )

        self.chat_area.insert(
            "end",
            f"{sender}:\n{message}\n\n"
        )

        self.chat_area.config(
            state="disabled"
        )

        self.chat_area.see("end")
