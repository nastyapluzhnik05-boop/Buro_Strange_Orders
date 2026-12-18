"""Сохранение и загрузка проектов афиш в формате JSON."""

import json
from pathlib import Path

try:
    from templates import get_template
except ImportError:  # запуск как пакет
    from ..templates import get_template

REQUIRED_FIELDS = (
    "title",
    "description",
    "date",
    "time",
    "place",
    "template"
)

OPTIONAL_FIELDS = (
    "audience",
    "style",
    "colors",
    "image_description"
)

def _validate_poster_data(poster_data):
    if not isinstance(poster_data, dict):
        raise TypeError("Данные афиши должны быть словарём.")

    missing = [key for key in REQUIRED_FIELDS if key not in poster_data]
    if missing:
        raise ValueError("В данных афиши отсутствуют поля: " + ", ".join(missing))

    template_id = poster_data.get("template")
    if not isinstance(template_id, str) or not template_id.strip():
        raise ValueError("Не указан идентификатор шаблона.")
    # Проверяем, что такой шаблон действительно существует.
    get_template(template_id)


def save_project(poster_data, file_path):
    """Сохраняет данные афиши в JSON. Возвращает абсолютный путь к файлу."""
    _validate_poster_data(poster_data)
    if not file_path:
        raise ValueError("Не выбран путь для сохранения проекта.")

    path = Path(file_path).expanduser().resolve()
    if path.suffix.lower() != ".json":
        path = path.with_suffix(".json")
    path.parent.mkdir(parents=True, exist_ok=True)

    project = {
        "poster_data": {
            key: poster_data[key]
            for key in REQUIRED_FIELDS + OPTIONAL_FIELDS
            if key in poster_data
        }
    }
    with path.open("w", encoding="utf-8") as file:
        json.dump(project, file, ensure_ascii=False, indent=4)
    return str(path)


def load_project(file_path):
    """Загружает JSON-проект и возвращает словарь poster_data."""
    if not file_path:
        raise ValueError("Не выбран файл проекта.")

    path = Path(file_path).expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Файл проекта не найден: {path}")

    try:
        with path.open("r", encoding="utf-8") as file:
            project = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(f"Файл проекта содержит повреждённый JSON: {error}") from error
    except UnicodeDecodeError as error:
        raise ValueError("Файл проекта имеет неверную кодировку. Используйте UTF-8.") from error

    # Поддерживаем и обёрнутый формат, и старый JSON со словарём напрямую.
    poster_data = project.get("poster_data") if isinstance(project, dict) else None
    if poster_data is None and isinstance(project, dict):
        poster_data = project
    _validate_poster_data(poster_data)
    return poster_data


def save_project_dialog(poster_data, parent=None):
    """Открывает диалог выбора места и сохраняет проект; отмена возвращает None."""
    from tkinter import filedialog

    selected = filedialog.asksaveasfilename(
        parent=parent,
        title="Сохранить проект афиши",
        defaultextension=".json",
        filetypes=[("Проект афиши (*.json)", "*.json"), ("Все файлы", "*.*")],
    )
    return save_project(poster_data, selected) if selected else None


def load_project_dialog(parent=None):
    """Открывает диалог выбора JSON-проекта; отмена возвращает None."""
    from tkinter import filedialog

    selected = filedialog.askopenfilename(
        parent=parent,
        title="Открыть проект афиши",
        filetypes=[("Проект афиши (*.json)", "*.json"), ("Все файлы", "*.*")],
    )
    return load_project(selected) if selected else None
