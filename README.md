# Buro_Strange_Orders
Приложение для создания и редактирования афиш мероприятий с помощью локальной языковой модели. Пользователь описывает мероприятие, ИИ-помощник собирает и уточняет данные, после чего они передаются в редактор афиши.

## Возможности проекта
- Главное окно для ввода заявки на создание афиши
- Локальный ИИ-помощник на базе Ollama
- Сбор и уточнение информации о мероприятии
- Три шаблона оформления: secret, horror, retro
- Редактор афиши
- Экспорт готовой афиши в PNG
- Сохранение и загрузка проектов в формате JSON

## Используемые технологии
- Python — основная логика приложения
- Tkinter — графический интерфейс
- Ollama — запуск локальной языковой модели
- Qwen 3.5 4B (qwen3.5:4b) — модель ИИ-помощника
- Pillow — обработка изображений и экспорт афиш
- JSON — сохранение данных проектов

## Требования
Для работы приложения необходимы:

- Python 3.14 или совместимая версия
- Установленная Ollama
- Загруженная модель qwen3.5:4b
- Операционная система Windows рекомендуется для текущей версии проекта

## Установка и запуск

### 1. Клонирование репозитория
git clone https://github.com/nastyapluzhnik05-boop/Buro_Strange_Orders.git
cd Buro_Strange_Orders

### 2. Создание виртуального окружения
Для Windows PowerShell:
python -m venv .venv
.\.venv\Scripts\Activate.ps1

Если PowerShell блокирует активацию, можно использовать командную строку:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

Затем повторить активацию:
.\.venv\Scripts\Activate.ps1

### 3. Установка зависимостей
python -m pip install -r requirements.txt

### 4. Установка Ollama
Скачать Ollama можно с официального сайта:
https://ollama.com/download

После установки необходимо загрузить модель:
ollama pull qwen3.5:4b

1. Если ollama не добавилась в Path и не распознаётся как командлета, то выполните:
Test-Path "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe"

Если результат True, Ollama находится по стандартному пути

2. Проверяем запуск напрямую:
& "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe" --version

Если появилась версия Ollama — установка работает

3. Добавляем Ollama в PATH:

$ollamaPath = "$env:LOCALAPPDATA\Programs\Ollama"
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")

if ($userPath -notlike "*$ollamaPath*") {
    [Environment]::SetEnvironmentVariable(
        "Path",
        "$userPath;$ollamaPath",
        "User"
    )
}

После этого нужно полностью закрыть PowerShell и открыть заново

Проверяем наличие команды:
ollama --version
ollama list

Затем повторить загрузку модели:
ollama pull qwen3.5:4b

В списке должна присутствовать модель qwen3.5:4b

Ollama должна быть запущена во время использования ИИ-помощника. Загружать модель повторно при каждом запуске приложения не требуется

### 5. Запуск приложения
Из корневой папки проекта выполнить:
python -m interface.main_window

## Структура проекта
Buro_Strange_Orders/
│
├── ai_assistant/          # ИИ-помощник и системные инструкции
│   ├── assistant.py
│   └── prompts.py
│
├── interface/             # Графический интерфейс и редактор
│   ├── main_window.py
│   ├── chat_window.py
│   └── editor.py
│
├── poster/                # Данные афиши, экспорт и проекты
│   ├── poster_data.py
│   ├── export.py
│   └── project.py
│
├── templates/             # Шаблоны оформления афиш
│   ├── secret.py
│   ├── horror.py
│   └── retro.py
│
├── fonts/                 # Шрифты проекта
├── projects/              # Сохранённые проекты
├── main.py                # Точка объединения модулей (в разработке)
├── requirements.txt       # Python-зависимости
└── README.md              # Описание проекта


## Примечания

- requirements.txt содержит только внешние Python-библиотеки
- Tkinter, JSON и pathlib входят в стандартную библиотеку Python
- Ollama и языковая модель устанавливаются отдельно и не устанавливаются через pip
- Для работы ИИ-помощника необходим запущенный локальный сервис Ollama и загруженная модель qwen3.5:4b
- Данные проектов сохраняются в формате JSON, готовые изображения экспортируются в PNG
