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

        # История общения
        self.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

        # Данные будущей афиши
        self.poster_data = create_poster_data()


    def ask(self, message):
        # Добавляем сообщение пользователя
        self.messages.append({
            "role": "user",
            "content": message
        })

        # Отправляем запрос нейронке
        response = ollama.chat(
            model=self.model,
            messages=self.messages
        )

        # Получаем текст ответа
        answer = response.message.content
        print("ОТВЕТ НЕЙРОСЕТИ:")
        print(answer)

        data = json.loads(answer)

        update_poster_data(
            self.poster_data,
            data["poster_data"]
        )

        missing = get_missing_fields(self.poster_data)

        print("Данные афиши:", self.poster_data)
        print("Не хватает:", missing)
        # Сохраняем ответ в историю
        self.messages.append({
            "role": "assistant",
            "content": answer
        })

        return answer