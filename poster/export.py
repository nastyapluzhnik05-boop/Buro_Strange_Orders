from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

from templates import get_template


# ==========================================
# ЦВЕТОВАЯ ПАЛИТРА
# ==========================================

BG_TOP = "#171B17"
BG_BOTTOM = "#25291D"
GOLD = "#B5A16B"
LIGHT_GOLD = "#D5C69B"
MUTED_GOLD = "#756B4B"
PANEL = "#20251E"
WHITE = "#E4DEC9"


# ==========================================
# ШРИФТЫ
# ==========================================

def load_font(size, bold=False, style="body"):
    if style == "title":
        path = "C:/Windows/Fonts/impact.ttf"
    elif bold:
        path = "C:/Windows/Fonts/arialbd.ttf"
    else:
        path = "C:/Windows/Fonts/arial.ttf"

    if not Path(path).exists():
        path = "C:/Windows/Fonts/arial.ttf"

    return ImageFont.truetype(path, size)


# ==========================================
# ГРАДИЕНТ
# ==========================================

def create_gradient(width, height):
    image = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(image)

    top = (23, 27, 23)
    bottom = (39, 42, 29)

    for y in range(height):
        ratio = y / height

        color = tuple(
            int(top[i] * (1 - ratio) + bottom[i] * ratio)
            for i in range(3)
        )

        draw.line((0, y, width, y), fill=color)

    return image


# ==========================================
# ВСПОМОГАТЕЛЬНЫЕ ЭЛЕМЕНТЫ
# ==========================================

def draw_frame(draw, width, height):
    """Рисует архивную двойную рамку."""

    draw.rounded_rectangle(
        (15, 15, width - 15, height - 15),
        radius=16,
        outline=MUTED_GOLD,
        width=2
    )

    draw.rectangle(
        (28, 28, width - 28, height - 28),
        outline=GOLD,
        width=1
    )

    # Уголки
    corners = [
        (42, 42, 1, 1),
        (width - 42, 42, -1, 1),
        (42, height - 42, 1, -1),
        (width - 42, height - 42, -1, -1)
    ]

    for x, y, dx, dy in corners:
        draw.line(
            (x, y, x + dx * 25, y),
            fill=LIGHT_GOLD,
            width=2
        )

        draw.line(
            (x, y, x, y + dy * 25),
            fill=LIGHT_GOLD,
            width=2
        )


def draw_seal(draw, x, y):
    """Создаёт декоративную архивную печать."""

    draw.ellipse(
        (x - 43, y - 43, x + 43, y + 43),
        outline=GOLD,
        width=2
    )

    draw.ellipse(
        (x - 35, y - 35, x + 35, y + 35),
        outline=MUTED_GOLD,
        width=1
    )

    font = load_font(35, bold=True)

    draw.text(
        (x, y),
        "B",
        fill=LIGHT_GOLD,
        font=font,
        anchor="mm"
    )


def draw_stamp(draw, x, y, text):
    """Рисует штамп секретности."""

    font = load_font(19, bold=True)

    draw.rectangle(
        (x, y, x + 180, y + 42),
        outline=GOLD,
        width=2
    )

    draw.text(
        (x + 90, y + 21),
        text,
        fill=GOLD,
        font=font,
        anchor="mm"
    )


def wrap_text(draw, text, font, max_width):
    """Переносит длинный текст на несколько строк."""

    words = str(text).split()
    lines = []
    current = ""

    for word in words:
        test = current + " " + word if current else word

        if draw.textlength(test, font=font) <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word

    if current:
        lines.append(current)

    return lines


# ==========================================
# СОЗДАНИЕ АФИШИ
# ==========================================

# ==========================================
# RETRO: СОЗДАНИЕ ПИКСЕЛЬНОЙ АФИШИ
# ==========================================

def create_pixel_background(width, height):
    """Создаёт пиксельный градиентный фон."""

    small = Image.new("RGB", (60, 90))
    draw = ImageDraw.Draw(small)

    top = (41, 0, 120)
    bottom = (35, 5, 100)

    for y in range(90):
        ratio = y / 90

        color = tuple(
            int(top[i] * (1 - ratio) + bottom[i] * ratio)
            for i in range(3)
        )

        draw.line((0, y, 60, y), fill=color)

    return small.resize(
        (width, height),
        Image.Resampling.NEAREST
    )


def draw_pixel_star(draw, x, y, size, color):
    """Рисует четырёхконечную пиксельную звезду."""

    pixels = [
        (2, 0, 2, 2),
        (1, 2, 4, 2),
        (0, 4, 6, 2),
        (1, 6, 4, 2),
        (2, 8, 2, 2),
    ]

    for px, py, w, h in pixels:
        draw.rectangle(
            (
                x + px * size,
                y + py * size,
                x + (px + w) * size,
                y + (py + h) * size
            ),
            fill=color
        )


def draw_centered_text(draw, y, text, font, color, width=600):
    """Размещает текст по центру."""

    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]

    x = (width - text_width) // 2

    draw.text(
        (x, y),
        text,
        fill=color,
        font=font
    )


def create_retro_poster(poster_data, output_path):
    """Создаёт пиксельную ретро-афишу."""

    width = 600
    height = 900

    image = create_pixel_background(width, height)
    draw = ImageDraw.Draw(image)

    # Цвета
    white = "#E8F5FF"
    pink = "#FF69B4"
    turquoise = "#50E2C0"
    yellow = "#FFE45C"
    purple = "#5830B8"

    # Пиксельный шрифт
    font_path = (
        Path(__file__).resolve().parent.parent
        / "fonts"
        / "PixelifySans.ttf"
    )

    if not font_path.exists():
        raise FileNotFoundError(
            f"Не найден шрифт: {font_path}"
        )

    small_font = ImageFont.truetype(str(font_path), 20)
    title_font = ImageFont.truetype(str(font_path), 48)
    text_font = ImageFont.truetype(str(font_path), 25)
    info_font = ImageFont.truetype(str(font_path), 23)
    button_font = ImageFont.truetype(str(font_path), 24)

    # Внешняя рамка
    draw.rectangle(
        (15, 15, width - 15, height - 15),
        outline=turquoise,
        width=5
    )

    draw.rectangle(
        (25, 25, width - 25, height - 25),
        outline=pink,
        width=2
    )

    # Верхняя панель
    draw.text(
        (45, 50),
        "PIXEL WORLD",
        fill=yellow,
        font=small_font
    )

    bbox = draw.textbbox(
        (0, 0), "PLAYER 1",
        font=small_font
    )

    player_width = bbox[2] - bbox[0]

    draw.text(
        (width - 45 - player_width, 50),
        "PLAYER 1",
        fill=turquoise,
        font=small_font
    )

    draw.line(
        (40, 90, width - 40, 90),
        fill=pink,
        width=4
    )

    # Пиксельные звёздочки
    for x, y, size in [
        (65, 125, 3),
        (490, 145, 3),
        (520, 290, 2),
        (75, 355, 2),
        (470, 390, 2),
    ]:
        draw_pixel_star(draw, x, y, size, yellow)

    # Заголовок
    title = poster_data.get("title", "RETRO NIGHT")

    draw_centered_text(
        draw, 200, title,
        title_font, white
    )

    # Декоративная линия
    draw.rectangle(
        (200, 275, 400, 285),
        fill=pink
    )

    draw.rectangle(
        (400, 275, 420, 285),
        fill=turquoise
    )

    # Кнопка PRESS START
    draw.rectangle(
        (170, 325, 430, 390),
        fill=pink
    )

    draw.rectangle(
        (178, 333, 422, 382),
        fill=turquoise
    )

    draw_centered_text(
        draw, 345, "PRESS START",
        button_font, purple
    )

    # Описание мероприятия
    description = poster_data.get(
        "description",
        "Приглашаем в игровую вселенную!"
    )

    # Перенос длинного описания
    words = description.split()
    lines = []
    current_line = ""
    for word in words:
        test_line = (
            current_line + " " + word
            if current_line else word
        )

        if draw.textlength(
            test_line, font=text_font
        ) <= width - 100:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)
            current_line = word

    if current_line:
        lines.append(current_line)

    # Вывод описания по центру
    y = 440

    for line in lines[:2]:
        draw_centered_text(
            draw, y, line,
            text_font, white
        )
        y += 35

    # Информационная панель
    draw.rectangle(
        (35, 535, width - 35, 710),
        fill="#290078",
        outline=turquoise,
        width=4
    )

    # Дата и время
    date = poster_data.get("date", "Пятница")
    time = poster_data.get("time", "22:00")

    draw_centered_text(
        draw, 555, "DATE / TIME",
        small_font, yellow
    )

    draw_centered_text(
        draw, 595, f"{date} • {time}",
        info_font, white
    )

    # Разделитель
    draw.line(
        (75, 640, width - 75, 640),
        fill=pink,
        width=2
    )

    # Место проведения
    draw_centered_text(
        draw, 655, "LOCATION",
        small_font, yellow
    )

    place = poster_data.get(
        "place",
        "Место проведения"
    )

    draw_centered_text(
        draw, 685, place,
        info_font, white
    )

    # Нижняя панель
    draw.line(
        (45, 755, width - 45, 755),
        fill=pink,
        width=4
    )

    draw_centered_text(
        draw, 780, "PRESS START TO PLAY",
        small_font, yellow
    )

    # Пиксельные сердечки
    for x in [245, 275, 305, 335]:

        # Верхние части сердечка
        draw.rectangle(
            (x, 830, x + 8, 838),
            fill=pink
        )

        draw.rectangle(
            (x + 12, 830, x + 20, 838),
            fill=pink
        )

        # Основная часть
        draw.rectangle(
            (x - 4, 838, x + 24, 846),
            fill=pink
        )

        # Нижняя часть
        draw.rectangle(
            (x, 846, x + 20, 850),
            fill=pink
        )

    # Сохранение PNG
    Path(output_path).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    image.save(output_path, format="PNG")

    return output_path

def create_poster(poster_data, output_path="poster.png"):

    template = get_template(
        poster_data.get("template", "secret")
    )

    # Если выбран Retro — создаём пиксельную афишу
    if template["id"] == "retro":
        return create_retro_poster(
            poster_data,
            output_path
        )

    width = template["size"]["width"]
    height = template["size"]["height"]

    image = create_gradient(width, height)
    draw = ImageDraw.Draw(image)

    # Шрифты
    small_font = load_font(14)
    label_font = load_font(16, bold=True)

    title_font = load_font(58, style="title")
    description_font = load_font(21)
    info_font = load_font(20, bold=True)

    # ======================================
    # ФОН И РАМКА
    # ======================================

    # Тонкая архивная сетка
    for x in range(60, width, 40):
        draw.line(
            (x, 130, x, height - 80),
            fill="#292D23",
            width=1
        )

    for y in range(140, height - 80, 40):
        draw.line(
            (40, y, width - 40, y),
            fill="#292D23",
            width=1
        )

    draw_frame(draw, width, height)

    # Декоративная печать
    draw_seal(draw, width - 105, 190)

    # ======================================
    # ВЕРХНЯЯ ЧАСТЬ
    # ======================================

    draw.text(
        (48, 48),
        "BUREAU OF STRANGE ORDERS",
        fill=GOLD,
        font=small_font
    )

    draw.text(
        (width - 175, 48),
        "ARCHIVE № 001",
        fill=LIGHT_GOLD,
        font=small_font
    )

    draw.line(
        (45, 85, width - 45, 85),
        fill=GOLD,
        width=2
    )

    # ======================================
    # ЗАГОЛОВОК
    # ======================================

    draw.text(
        (45, 130),
        "CLASSIFIED FILE",
        fill=MUTED_GOLD,
        font=label_font
    )

    title = poster_data.get(
        "title",
        "НОЧНАЯ ИГРА"
    )

    draw.text(
        (45, 170),
        title,
        fill=LIGHT_GOLD,
        font=title_font
    )

    draw.line(
        (45, 250, 150, 250),
        fill=GOLD,
        width=5
    )

    # ======================================
    # ОПИСАНИЕ
    # ======================================

    description = poster_data.get(
        "description",
        "Описание мероприятия"
    )

    y = 290

    for line in wrap_text(
        draw,
        description,
        description_font,
        width - 100
    ):
        draw.text(
            (45, y),
            line,
            fill=WHITE,
            font=description_font
        )

        y += 32

    # ======================================
    # ИНФОРМАЦИОННЫЙ БЛОК
    # ======================================

    draw.rounded_rectangle(
        (38, 470, width - 38, 680),
        radius=5,
        fill=PANEL,
        outline=GOLD,
        width=2
    )

    # Дата
    draw.text(
        (60, 500),
        "DATE / TIME",
        fill=GOLD,
        font=label_font
    )

    date = poster_data.get("date", "Пятница")
    time = poster_data.get("time", "22:00")

    draw.text(
        (60, 535),
        f"{date}  •  {time}",
        fill=LIGHT_GOLD,
        font=info_font
    )

    # Разделитель
    draw.line(
        (60, 585, width - 60, 585),
        fill=MUTED_GOLD,
        width=1
    )

    # Место
    draw.text(
        (60, 605),
        "LOCATION",
        fill=GOLD,
        font=label_font
    )

    place = poster_data.get(
        "place",
        "Штаб организаторов"
    )

    draw.text(
        (60, 638),
        place,
        fill=LIGHT_GOLD,
        font=info_font
    )

    # ======================================
    # ШТАМП СЕКРЕТНОСТИ
    # ======================================

    draw_stamp(
        draw,
        width - 225,
        720,
        "CLASSIFIED"
    )

    # ======================================
    # НИЖНЯЯ ЧАСТЬ
    # ======================================

    draw.line(
        (45, 790, width - 45, 790),
        fill=GOLD,
        width=2
    )

    draw.text(
        (45, 810),
        "CONFIDENTIAL DOCUMENT",
        fill=MUTED_GOLD,
        font=small_font
    )

    draw.text(
        (width - 165, 810),
        "FILE № 001",
        fill=GOLD,
        font=small_font
    )

    # ======================================
    # СОХРАНЕНИЕ
    # ======================================

    Path(output_path).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    image.save(output_path, format="PNG")

    return output_path