import ollama
import json

from ai_assistant.prompts import SYSTEM_PROMPT
from poster.poster_data import (
    create_poster_data,
    update_poster_data,
    get_missing_fields
)

class PosterAssistant:

    def __init__(self, model="qwen3.5:4b"):
        self.model = model
        self.messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
        self.poster_data = create_poster_data()
        self.confirmed = False



    def process_response(self, answer):
        """Обрабатывает ответ нейросети и обновляет данные афиши."""
        import re

        clean_answer = answer.strip()

        # Убираем Markdown-обрамление JSON
        if clean_answer.startswith("```"):
            clean_answer = clean_answer.split("\n", 1)[-1]

        if clean_answer.endswith("```"):
            clean_answer = clean_answer[:-3].strip()

        # Исправляем недопустимые обратные слеши в JSON
        clean_answer = re.sub(
            r'\\(?!["\\/bfnrtu])',
            r'\\\\',
            clean_answer
        )

        try:
            data = json.loads(clean_answer)

            if not isinstance(data, dict):
                raise ValueError("Ответ должен быть JSON-объектом.")

            # Если модель забыла poster_data, не теряем диалог.
            new_data = data.get("poster_data", {})

            if not isinstance(new_data, dict):
                new_data = {}

            # Обновляем только полученные данные.
            update_poster_data(
                self.poster_data,
                new_data
            )

            missing = get_missing_fields(self.poster_data)

            # Формируем единый корректный формат ответа для интерфейса.
            normalized_data = {
                "reply": data.get(
                    "reply",
                    "Продолжим заполнение афиши. "
                    "Расскажите недостающую информацию."
                ),
                "poster_data": self.poster_data.copy(),
                "missing_fields": missing,
                "ready_for_confirmation": len(missing) == 0
            }

            normalized_answer = json.dumps(
                normalized_data,
                ensure_ascii=False
            )

        except (json.JSONDecodeError, ValueError) as error:
            print("Ошибка обработки ответа нейросети:", error)
            return None

        self.messages.append({
            "role": "assistant",
            "content": normalized_answer
        })

        print("Данные афиши:", self.poster_data)
        print("Не хватает:", missing)

        return normalized_answer

    def get_state(self):
        """Возвращает текущее состояние создания афиши."""

        missing = get_missing_fields(self.poster_data)

        return {
            "poster_data": self.poster_data.copy(),
            "missing_fields": missing,
            "ready_for_confirmation": len(missing) == 0,
            "confirmed": self.confirmed
        }


    def confirm_poster(self):
        """Подтверждает данные, если обязательные поля заполнены."""

        missing = get_missing_fields(self.poster_data)

        if missing:
            return {
                "success": False,
                "message": "Не все обязательные данные заполнены.",
                "missing_fields": missing
            }

        self.confirmed = True

        return {
            "success": True,
            "message": "Данные афиши подтверждены.",
            "poster_data": self.poster_data.copy()
        }
        

    def ask(self, message):
        """Отправляет сообщение нейросети и получает ответ."""

        self.confirmed = False

        self.messages.append({
            "role": "user",
            "content": message
        })

        try:
            response = ollama.chat(
                model=self.model,
                messages=self.messages,
                think=False
            )

            answer = response.message.content

        except Exception as error:
            print("Ошибка обращения к Ollama:", error)

            # Удаляем сообщение, если запрос не удался
            self.messages.pop()

            return None

        print("ОТВЕТ НЕЙРОСЕТИ:")
        print(repr(answer))

        if not answer or not answer.strip():
            print("Ошибка: нейросеть вернула пустой ответ.")
            self.messages.pop()
            return None

        result = self.process_response(answer)

        if result is None:
            self.messages.pop()

        return result
