import tkinter as tk
import threading
import json

<<<<<<< HEAD
from interface.template_selection import TemplateSelectionWindow
=======
from interface.editor import PosterEditor
>>>>>>> a7714732d58e551beca9c39163f8f74f553cc050
from ai_assistant.assistant import PosterAssistant


class ChatWindow:

    def __init__(
        self,
        root,
        initial_message,
        assistant=None,
        on_confirm=None
    ):

        self.root = root
        self.assistant = assistant or PosterAssistant()
        self.on_confirm = on_confirm

        self.is_processing = False
        self.summary_shown = False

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

        self.chat_area.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Показываем первоначальную заявку
        self.add_message("Вы", initial_message)

        input_frame = tk.Frame(
            self.window,
            bg="#171A23"
        )

        input_frame.pack(
            fill="x",
            padx=20,
            pady=15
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

        self.confirm_button = tk.Button(
            self.window,
<<<<<<< HEAD
            text="✦ ПЕРЕЙТИ К ВЫБОРУ ОФОРМЛЕНИЯ ✦",
=======
            text="ПОДТВЕРДИТЬ ДАННЫЕ И ОТКРЫТЬ РЕДАКТОР",
>>>>>>> a7714732d58e551beca9c39163f8f74f553cc050
            font=("Arial", 10, "bold"),
            bg="#E7C77A",
            fg="#252936",
            relief="flat",
            cursor="hand2",
            state="disabled",
            command=self.confirm_and_open_editor
        )

        self.confirm_button.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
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

    def format_poster_summary(self, data):
        fields = {
            "title": "Название",
            "description": "Описание",
            "date": "Дата",
            "time": "Время",
            "place": "Место",
            "audience": "Аудитория",
            "style": "Стиль",
            "colors": "Цвета",
            "font_mood": "Настроение шрифта",
            "image_description": "Фоновое изображение",
            "template": "Шаблон"
        }

        lines = ["СОБРАННЫЕ ДАННЫЕ АФИШИ:\n"]

        for key, label in fields.items():
            value = data.get(key)

            if value:
                lines.append(f"{label}: {value}")

        return "\n".join(lines)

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

        if answer is None:
            self.add_message(
                "Помощник",
                "Не удалось получить ответ от нейросети. "
                "Попробуйте отправить сообщение ещё раз."
            )
            return

        state = self.assistant.get_state()

        if state["ready_for_confirmation"]:
            self.confirm_button.config(state="normal")

            if not self.summary_shown:
                summary = self.format_poster_summary(
                    state["poster_data"]
                )
                self.add_message("Помощник", summary)
                self.summary_shown = True
            else:
                reply = self.extract_reply(answer)
                self.add_message("Помощник", reply)

        else:
            reply = self.extract_reply(answer)
            self.add_message("Помощник", reply)

    def confirm_and_open_editor(self):
        result = self.assistant.confirm_poster()

        if not result["success"]:
            self.add_message(
                "Помощник",
                "Не удалось подтвердить афишу. "
                "Проверьте, заполнены ли все обязательные поля."
            )
            return

        self.confirm_button.config(state="disabled")
<<<<<<< HEAD

        self.add_message(
            "Помощник",
            "Данные подтверждены! Теперь выберите оформление вашей афиши."
        )

        poster_data = result["poster_data"]

    # Открываем окно выбора шаблона
        self.template_window = TemplateSelectionWindow(
            self.root,
            poster_data
        )

=======

        self.add_message(
            "Помощник",
            "Данные подтверждены! Открываю редактор афиш."
        )

        if self.on_confirm:
            self.on_confirm(result["poster_data"])
        else:
            self.editor = PosterEditor(
                self.root,
                result["poster_data"]
            )
>>>>>>> a7714732d58e551beca9c39163f8f74f553cc050

    def send_message(self, event=None):

        message = self.message_input.get().strip()

        if not message or self.is_processing:
            return "break"

        self.add_message("Вы", message)

        self.message_input.delete(0, "end")

        self.request_assistant(message)

        return "break"