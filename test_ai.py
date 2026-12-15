
from ai_assistant.assistant import PosterAssistant


assistant = PosterAssistant()

print("Бюро странных заказов")
print("Опишите, какую афишу вы хотите создать.")
print("Для выхода введите 'выход'.")

while True:
    user_text = input("\nВы: ")

    if user_text.lower() == "выход":
        print("Работа завершена.")
        break

    if not user_text.strip():
        print("Введите сообщение.")
        continue

    try:
        answer = assistant.ask(user_text)
        print("\nПомощник:", answer)

    except Exception as error:
        print("\nНе удалось получить ответ от ИИ:", error)
