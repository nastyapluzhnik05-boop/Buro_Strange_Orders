import tkinter as tk

from interface.main_window import MainWindow
from interface.chat_window import ChatWindow
from interface.template_selection import TemplateSelectionWindow
from interface.editor import PosterEditor
from ai_assistant.assistant import PosterAssistant



class ApplicationController:
    """Управляет переходами между окнами приложения."""

    def __init__(self, root):
        self.root = root

        self.assistant = None
        self.chat_window = None
        self.template_window = None
        self.editor = None

        self.main_window = MainWindow(
            root,
            controller=self
        )       

    def open_chat(self, initial_message):
        """Создает помощника и открывает окно чата."""

        self.assistant = PosterAssistant()

        self.chat_window = ChatWindow(
            self.root,
            initial_message,
            assistant=self.assistant,
            on_confirm=self.open_template_selection
        )

    def open_template_selection(self, poster_data):
        """Открывает окно выбора оформления."""

        if self.chat_window:
            self.chat_window.window.destroy()
            self.chat_window = None

        self.template_window = TemplateSelectionWindow(
            self.root,
            poster_data,
            on_continue=self.open_editor
        )

    def open_editor(self, poster_data):
        """Открывает редактор с выбранным оформлением."""

        if self.template_window:
            self.template_window.window.destroy()
            self.template_window = None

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