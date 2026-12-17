
import tkinter as tk


class ChatWindow:

    def __init__(self, root, initial_message):

        self.root = root

        self.window = tk.Toplevel(root)
        self.window.title("Бюро странных заказов — Чат")
        self.window.geometry("700x600")
        self.window.configure(bg="#171A23")

        # Заголовок чата
        tk.Label(
            self.window,
            text="ПОМОЩНИК БЮРО",
            font=("Arial", 18, "bold"),
            fg="#E7C77A",
            bg="#171A23"
        ).pack(pady=20)

        # Область переписки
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

        # Первое сообщение пользователя
        self.add_message("Вы", initial_message)

        # Приветствие помощника
        self.add_message(
            "Помощник",
            "Здравствуйте! Расскажите подробнее о вашем мероприятии."
        )

        # Нижняя панель для ввода сообщений
        input_frame = tk.Frame(
            self.window,
            bg="#171A23"
        )

        input_frame.pack(
            fill="x",
            padx=20,
            pady=15
        )

        # Поле ввода
        self.message_input = tk.Entry(
            input_frame,
            font=("Arial", 12),
            bg="#F4F0E8",
            fg="#252936",
            relief="flat"
        )

        self.message_input.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=10,
            padx=(0, 10)
        )

        # Кнопка отправки
        self.send_button = tk.Button(
            input_frame,
            text="ОТПРАВИТЬ",
            font=("Arial", 10, "bold"),
            bg="#E7C77A",
            fg="#252936",
            relief="flat",
            cursor="hand2",
            command=self.send_message
        )

        self.send_button.pack(
            side="right",
            ipadx=10,
            ipady=8
        )

        # Отправка сообщения по Enter
        self.message_input.bind(
            "<Return>",
            self.send_message
        )

    # Добавление сообщения в переписку
    def add_message(self, sender, message):

        self.chat_area.config(state="normal")

        self.chat_area.insert(
            "end",
            f"{sender}:\n{message}\n\n"
        )

        self.chat_area.config(state="disabled")

        self.chat_area.see("end")

    # Отправка сообщения
    def send_message(self, event=None):

        message = self.message_input.get().strip()

        # Не отправляем пустые сообщения
        if not message:
            return "break"

        # Показываем сообщение пользователя
        self.add_message("Вы", message)

        # Очищаем поле ввода
        self.message_input.delete(0, "end")

        # Временный ответ вместо ИИ
        self.add_message(
            "Помощник",
            "Спасибо за уточнение! Я записал ваше сообщение. "
            "Скоро смогу помочь вам с созданием афиши."
        )

        return "break"
