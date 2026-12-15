import ollama
class PosterAssistant:
    def __init__(self, model="qwen3.5:4b"):
        self.model = model
        self.messages = [
            {
                "role": "system",
                "content": prompts.py
            }
        ]

    def ask(self, user_text):
        self.messages.append({
            "role": "user",
            "content": user_text
        })

        response = ollama.chat(
            model=self.model,
            messages=self.messages,
            think=False
        )

        answer = response.message.content

        self.messages.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    required_fields = [
        "title",
        "description",
        "date",
        "time",
        "place"
    ]

    missing = [
        field
        for field in required_fields
        if not poster_data.get(field)
    ]

    if not missing:
        print("Можно показать подтверждение")
    else:
        print("Не хватает данных:", missing)