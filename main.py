from ai_assistant.assistant import PosterAssistant

assistant = PosterAssistant()


def handle_user_message(message):
    assistant.ask(message)

    state = assistant.get_state()

    return state


def handle_confirmation():
    result = assistant.confirm_poster()

    if result["success"]:
        poster_data = result["poster_data"]

        # Здесь передаём данные в редактор афиш
        return poster_data

    return result