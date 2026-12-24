import tkinter as tk
import threading
import json
from tkinter import messagebox

from ai_assistant.assistant import PosterAssistant
from interface.editor import PosterEditor


class ChatWindow:

    def __init__(self, root, initial_message):

        self.root = root
        self.assistant = PosterAssistant()
        self.is_processing = False

        self.window = tk.Toplevel(root)
        self.window.title("Бюро странных заказов — Чат")
        self.window.geometry("700x600")
        self.window.configure(bg="#171A23")

        tk.Label(
            self.window,
            text="ПОМОЩНИК БЮРО",
            font=("Arial", 18, "bold"),
            fg="#E7C77A",
            bg="#171A23"
        ).pack(pady=20)

        self.chat_area = tk.Text(
            self.window,
            bg="#20232D",
            fg="white",
            font=("Arial", 12),
            wrap="word",
            state="disabled"
        )

        # Кнопка перехода к редактированию афиши

        self.edit_button = tk.Button(
            self.window,
            text="✦  ПЕРЕЙТИ К РЕДАКТИРОВАНИЮ АФИШИ  ✦",
            font=("Arial", 10, "bold"),
            bg="#E7C77A",
            fg="#252936",
            activebackground="#F1D99C",
            relief="flat",
            cursor="hand2",
            state="disabled",
            command=self.open_editor
        )

        self.edit_button.pack(
            side="bottom",
            fill="x",
            padx=20,
            pady=(0, 8),
            ipady=9
        )

        # Показываем первоначальную заявку
        self.add_message("Вы", initial_message)

        input_frame = tk.Frame(
            self.window,
            bg="#171A23"
        )

        input_frame.pack(
            side="bottom",
            fill="x",
            padx=20,
            pady=10
        )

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

        self.message_input.bind(
            "<Return>",
            self.send_message
        )

        # История переписки занимает оставшееся пространство
        # ВАЖНО: размещаем её последней!
        self.chat_area.pack(
            side="top",
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Сразу отправляем первоначальную заявку ИИ
        self.window.after(
            100,
            lambda: self.request_assistant(initial_message)
        )

    def add_message(self, sender, message):

        self.chat_area.config(state="normal")

        self.chat_area.insert(
            "end",
            f"{sender}:\n{message}\n\n"
        )

        self.chat_area.config(state="disabled")
        self.chat_area.see("end")

    def extract_reply(self, answer):
        """Извлекает текст ответа из JSON нейросети."""

        try:
            clean_answer = answer.strip()

            if clean_answer.startswith("```"):
                clean_answer = clean_answer.split("\n", 1)[-1]

            if clean_answer.endswith("```"):
                clean_answer = clean_answer[:-3].strip()

            data = json.loads(clean_answer)

            if isinstance(data, dict):
                return data.get("reply", answer)

        except (json.JSONDecodeError, AttributeError):
            pass

        return answer

    def request_assistant(self, message):

        if self.is_processing:
            return

        self.is_processing = True
        self.send_button.config(state="disabled")
        self.edit_button.config(state="disabled")

        self.add_message("Помощник", "Думаю над ответом...")

        def worker():

            answer = self.assistant.ask(message)

            self.window.after(
                0,
                lambda: self.show_response(answer)
            )

        threading.Thread(
            target=worker,
            daemon=True
        ).start()

    def show_response(self, answer):

        self.is_processing = False
        self.send_button.config(state="normal")

        # Убираем сообщение о загрузке
        self.chat_area.config(state="normal")

        content = self.chat_area.get("1.0", "end")

        if "Помощник:\nДумаю над ответом..." in content:
            start = content.rfind("Помощник:\nДумаю над ответом...")
            end = start + len("Помощник:\nДумаю над ответом...\n\n")
            self.chat_area.delete(f"1.0+{start}c", f"1.0+{end}c")

        self.chat_area.config(state="disabled")

        if answer is None:
            self.add_message(
                "Помощник",
                "Не удалось получить ответ от нейросети. "
                "Попробуйте отправить сообщение ещё раз."
            )
            return

        reply = self.extract_reply(answer)

        self.add_message("Помощник", reply)

        # Проверяем заполненность данных афиши
        # Проверяем заполненность данных афиши

        state = self.assistant.get_state()

        if state["ready_for_confirmation"]:

            self.add_message(
                "Помощник",
                "Все обязательные данные собраны! "
                "Теперь можно переходить к редактированию афиши."
            )

    # Активируем кнопку
            self.edit_button.config(state="normal")

        else:

            self.edit_button.config(state="disabled")

    def open_editor(self):

    # Проверяем данные, собранные нейросетью
        result = self.assistant.confirm_poster()

        if not result["success"]:

            messagebox.showwarning(
                "Данные афиши",
                "Сначала заполните обязательные поля: "
                "название, описание, дату, время и место."
            )

            return

    # Получаем данные афиши
        poster_data = result["poster_data"]

        try:

        # Открываем редактор и передаём ему данные
            PosterEditor(self.root, poster_data)

        except Exception as error:

            messagebox.showerror(
                "Не удалось открыть редактор",
                f"Произошла ошибка при открытии редактора:\n{error}"
            )

    def send_message(self, event=None):

        message = self.message_input.get().strip()

        if not message or self.is_processing:
            return "break"

        self.add_message("Вы", message)
        self.message_input.delete(0, "end")

        self.request_assistant(message)

        return "break"
