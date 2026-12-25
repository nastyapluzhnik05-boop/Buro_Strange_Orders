import tkinter as tk

from interface.main_window import MainWindow
from interface.chat_window import ChatWindow
from interface.editor import PosterEditor
from ai_assistant.assistant import PosterAssistant


class ApplicationController:
    """Центральный управляющий модуль приложения."""

    def __init__(self, root):
        self.root = root
        self.assistant = None
        self.chat_window = None
        self.editor = None

        self.main_window = MainWindow(
            root,
            controller=self
        )

    def open_chat(self, initial_message):
        """Создаёт ассистента и открывает чат."""

        self.assistant = PosterAssistant()

        self.chat_window = ChatWindow(
            self.root,
            initial_message,
            assistant=self.assistant,
            on_confirm=self.open_editor
        )

    def open_editor(self, poster_data):
        """Открывает редактор с подтверждёнными данными."""

        self.editor = PosterEditor(
            self.root,
            poster_data
        )


def main():
    root = tk.Tk()
    app = ApplicationController(root)
    root.mainloop()


if __name__ == "__main__":
    main()
