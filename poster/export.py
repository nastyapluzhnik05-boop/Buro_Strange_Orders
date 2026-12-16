from PIL import Image, ImageDraw, ImageFont, ImageColor
from pathlib import Path
import random
import math

try:
    from templates import get_template
except ImportError:
    from ..templates import get_template


PROJECT_ROOT = Path(__file__).resolve().parent.parent
GALLERY_DIR = PROJECT_ROOT / "projects" / "gallery"


def _resolve_output_path(output_path=None):
    """Возвращает абсолютный путь PNG; по умолчанию — папка галереи."""
    if output_path is None:
        output_path = GALLERY_DIR / "poster.png"
    path = Path(output_path).expanduser()
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    path = path.resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


# ==========================================
# ЦВЕТОВАЯ ПАЛИТРА
# ==========================================

SECRET_PALETTE = get_template("secret")["palette"]
BG_TOP = SECRET_PALETTE["background_top"]
BG_BOTTOM = SECRET_PALETTE["background_bottom"]
GOLD = SECRET_PALETTE["gold"]
LIGHT_GOLD = SECRET_PALETTE["light_gold"]
MUTED_GOLD = SECRET_PALETTE["muted_gold"]
PANEL = SECRET_PALETTE["panel"]
WHITE = SECRET_PALETTE["white"]


# ==========================================
# ШРИФТЫ
# ==========================================

def load_font(size, bold=False, style="body"):
    """Загружает шрифт для афиши «Секретное досье»."""
    if style == "title":
        windows_path = Path("C:/Windows/Fonts/impact.ttf")
        fallback_path = Path("/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf")
    elif bold:
        windows_path = Path("C:/Windows/Fonts/arialbd.ttf")
        fallback_path = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    else:
        windows_path = Path("C:/Windows/Fonts/arial.ttf")
        fallback_path = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")

    # Сначала используем исходные шрифты Windows, как в первоначальном проекте.
    if windows_path.exists():
        return ImageFont.truetype(str(windows_path), size)

    # Запасной вариант для запуска на Linux/macOS. PixelifySans здесь не используется.
    if fallback_path.exists():
        return ImageFont.truetype(str(fallback_path), size)

    return ImageFont.load_default()


# ==========================================
# ГРАДИЕНТ
# ==========================================

def create_gradient(width, height):
    image = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(image)

    # Цвета берутся из общего шаблона, а не дублируются отдельно.
    top = ImageColor.getrgb(BG_TOP)
    bottom = ImageColor.getrgb(BG_BOTTOM)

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

def draw_pixel_cloud(draw, x, y, color="#B9A4FF", size=3):
    """Маленькое облачко в стиле 8-bit."""

    pixels = [
        "0011100",
        "0111110",
        "1111111",
        "1111111",
        "0111110",
    ]

    for row, line in enumerate(pixels):
        for col, pixel in enumerate(line):
            if pixel == "1":
                x1 = x + col * size
                y1 = y + row * size

                draw.rectangle(
                    (
                        x1,
                        y1,
                        x1 + size - 1,
                        y1 + size - 1
                    ),
                    fill=color
                )


def draw_pixel_coin(draw, x, y, size=3):
    """Пиксельная игровая монетка."""

    pixels = [
        "0011100",
        "0111110",
        "1111111",
        "1111111",
        "1111111",
        "0111110",
        "0011100",
    ]

    for row, line in enumerate(pixels):
        for col, pixel in enumerate(line):
            if pixel == "1":
                x1 = x + col * size
                y1 = y + row * size

                draw.rectangle(
                    (
                        x1,
                        y1,
                        x1 + size - 1,
                        y1 + size - 1
                    ),
                    fill="#FFE45C"
                )

    # Маленький блик монетки
    draw.rectangle(
        (x + 9, y + 6, x + 11, y + 14),
        fill="#FFF2A0"
    )

def draw_centered_text(draw, y, text, font, color, width=600):
    """Размещает текст по центру."""

    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]

    # Компенсируем левый/верхний отступ глифов:
    # центрируем именно видимые пиксели текста, а не область шрифта.
    x = (width - text_width) // 2 - bbox[0]

    draw.text(
        (x, y - bbox[1]),
        text,
        fill=color,
        font=font
    )



def create_retro_poster(poster_data, output_path):
    output_path = _resolve_output_path(output_path)
    """Создаёт пастельную 8-bit афишу на сплошном лавандовом фоне."""

    template = get_template("retro")
    width = template["size"]["width"]
    height = template["size"]["height"]
    palette = template["palette"]
    BLACK_PLUM = palette["black_plum"]
    DEEP_PLUM = palette["deep_plum"]
    DEEPER_PLUM = palette["deeper_plum"]
    LAVENDER_TOP = palette["lavender_top"]
    LAVENDER_BOTTOM = palette["lavender_bottom"]
    LAVENDER_LIGHT = palette["lavender_light"]
    MINT = palette["mint"]
    PINK = palette["pink"]
    YELLOW = palette["yellow"]
    CREAM = palette["cream"]
    CLOUD = palette["cloud"]
    CLOUD_SHADE = palette["cloud_shade"]

    # Весь фон создаётся программно через Pillow — никаких PNG-файлов рядом не нужно.
    image = Image.new("RGB", (width, height))
    bg_draw = ImageDraw.Draw(image)
    gradient_stops = [
        (stop[0], tuple(stop[1])) for stop in palette["gradient_stops"]
    ]
    for yy in range(height):
        t = yy / max(1, height - 1)
        for idx in range(len(gradient_stops) - 1):
            p0, c0 = gradient_stops[idx]
            p1, c1 = gradient_stops[idx + 1]
            if p0 <= t <= p1:
                u = (t - p0) / (p1 - p0)
                rgb = tuple(int(c0[k] * (1 - u) + c1[k] * u) for k in range(3))
                break
        bg_draw.line((0, yy, width, yy), fill=rgb)
    draw = ImageDraw.Draw(image)

    font_path = (
        Path(__file__).resolve().parent.parent
        / "fonts"
        / "PixelifySans.ttf"
    )
    if not font_path.exists():
        raise FileNotFoundError(f"Не найден шрифт: {font_path}")

    def font(size):
        return ImageFont.truetype(str(font_path), size)

    def fit_font(text, max_width, start_size, min_size=12):
        size = start_size
        while size > min_size:
            candidate = font(size)
            if draw.textlength(str(text), font=candidate) <= max_width:
                return candidate
            size -= 1
        return font(min_size)

    def centered(y, text, chosen_font, color, shadow=True):
        text = str(text)
        bbox = draw.textbbox((0, 0), text, font=chosen_font)
        tw = bbox[2] - bbox[0]
        x = (width - tw) // 2 - bbox[0]
        if shadow:
            draw.text((x + 2, y - bbox[1] + 3), text,
                      font=chosen_font, fill=DEEPER_PLUM)
        draw.text((x, y - bbox[1]), text, font=chosen_font, fill=color)

    def pixel_cloud(x, y, scale=4, color=CLOUD):
        rows = [
            "000001111100000",
            "000111111111000",
            "001111111111110",
            "011111111111111",
            "111111111111111",
            "011111111111110",
            "001111111111100",
        ]
        for ry, row in enumerate(rows):
            for rx, bit in enumerate(row):
                if bit == "1":
                    draw.rectangle(
                        (x + rx * scale, y + ry * scale,
                         x + (rx + 1) * scale - 1, y + (ry + 1) * scale - 1),
                        fill=color
                    )
        for rx, ry, rw in [(3, 4, 4), (8, 5, 3), (11, 4, 2)]:
            draw.rectangle(
                (x + rx * scale, y + ry * scale,
                 x + (rx + rw) * scale - 1, y + (ry + 1) * scale - 1),
                fill=CLOUD_SHADE
            )

    def pixel_star(cx, cy, size=2, color=CREAM):
        """Четырёхконечная пиксельная звезда с ромбовидными лучами."""
        draw.rectangle((cx - size, cy - size * 4, cx + size, cy + size * 4), fill=color)
        draw.rectangle((cx - size * 4, cy - size, cx + size * 4, cy + size), fill=color)
        draw.rectangle((cx - size * 2, cy - size * 2, cx + size * 2, cy + size * 2), fill=color)
        draw.rectangle((cx - size, cy - size, cx + size, cy + size), fill=YELLOW)

    def heart(x, y, scale=4):
        pixels = (
            "01100110", "11111111", "11111111",
            "01111110", "00111100", "00011000",
        )
        for ry, row in enumerate(pixels):
            for rx, bit in enumerate(row):
                if bit == "1":
                    draw.rectangle(
                        (x + rx * scale, y + ry * scale,
                         x + (rx + 1) * scale - 1, y + (ry + 1) * scale - 1),
                        fill=YELLOW
                    )

    def panel(box, outline=MINT, fill=DEEP_PLUM, radius=15, line=4):
        draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=line)

    # Звёздное небо: детерминированная россыпь маленьких пиксельных звёзд.
    # Фиксированный seed даёт красивый, но стабильный результат при каждом запуске.
    rng = random.Random(2408)
    for _ in range(105):
        sx = rng.randint(27, width - 27)
        sy = rng.randint(115, height - 35)
        r = rng.choice((1, 1, 1, 2))
        color = rng.choice((CREAM, LAVENDER_LIGHT, PINK, MINT))
        draw.rectangle((sx, sy, sx + r, sy + r), fill=color)

    # Четырёхконечные мерцающие звёзды — крупнее обычной россыпи.
    sparkle_points = [
        (34, 190, 2, MINT), (566, 190, 2, YELLOW),
        (35, 285, 2, CREAM), (565, 300, 2, PINK),
        (35, 405, 2, LAVENDER_LIGHT), (565, 405, 2, PINK),
        (35, 530, 2, YELLOW), (565, 530, 2, MINT),
        (42, 730, 2, PINK), (558, 730, 2, LAVENDER_LIGHT),
        (72, 245, 2, YELLOW), (528, 245, 2, MINT),
        (72, 690, 2, MINT), (528, 690, 2, YELLOW),
    ]
    for sx, sy, size, color in sparkle_points:
        pixel_star(sx, sy, size, color)

    # Пиксельные облака разных размеров по краям афиши.
    # Центральные области остаются свободными для текста и карточек.
    cloud_positions = [
        (25, 178, 2, CLOUD), (500, 190, 2, LAVENDER_LIGHT),
        (18, 360, 2, LAVENDER_LIGHT), (510, 385, 2, CLOUD),
        (28, 690, 2, CLOUD), (495, 720, 2, LAVENDER_LIGHT),
        (70, 820, 2, CLOUD), (445, 825, 2, CLOUD),
        (235, 125, 1, LAVENDER_LIGHT), (365, 745, 1, CLOUD),
    ]
    for cx, cy, scale, color in cloud_positions:
        pixel_cloud(cx, cy, scale=scale, color=color)

    # Декоративная пиксельная рамка: двойной контур и ступенчатые уголки.
    draw.rounded_rectangle((12, 12, 588, 888), radius=24, outline=DEEP_PLUM, width=9)
    draw.rounded_rectangle((23, 23, 577, 877), radius=19, outline=PINK, width=4)
    draw.rounded_rectangle((31, 31, 569, 869), radius=16, outline=MINT, width=2)
    # Угловые пиксельные акценты.
    for x, y, sx, sy in [(35, 35, 1, 1), (565, 35, -1, 1),
                         (35, 865, 1, -1), (565, 865, -1, -1)]:
        # Pillow требует, чтобы x1 <= x2 и y1 <= y2.
        # Нормализуем координаты, сохраняя направление уголка.
        x1, x2 = sorted((x, x + sx * 16))
        y1, y2 = sorted((y, y + sy * 5))
        draw.rectangle((x1, y1, x2, y2), fill=YELLOW)

        x1, x2 = sorted((x, x + sx * 5))
        y1, y2 = sorted((y, y + sy * 16))
        draw.rectangle((x1, y1, x2, y2), fill=YELLOW)

    # Верхняя плашка — контрастная, чтобы логотип не терялся на небе.
    panel((42, 45, 558, 105), outline=MINT, fill=DEEP_PLUM, radius=13, line=3)
    draw.text((62, 58), "PIXEL WORLD", font=font(27), fill=CREAM)
    draw.text((470, 59), "+", font=font(29), fill=PINK)

    # Небольшой игровой статус.
    draw.text((48, 125), "LEVEL 01", font=font(24), fill=DEEPER_PLUM)
    player_text = "PLAYER 1"
    player_font = fit_font(player_text, 160, 24, 17)
    pw = draw.textlength(player_text, font=player_font)
    draw.text((552 - pw, 125), player_text, font=player_font, fill=DEEPER_PLUM)

    # Тонкий разделитель.
    draw.rectangle((43, 166, 557, 170), fill=PINK)

    # Заголовок с тёмной пиксельной тенью.
    title = str(poster_data.get("title", "RETRO NIGHT")).strip()
    title_font = fit_font(title, 510, 48, 25)
    centered(205, title, title_font, CREAM)

    subtitle = "ARCADE  •  8-BIT  •  PARTY"
    centered(270, subtitle, fit_font(subtitle, 500, 23, 16), DEEPER_PLUM, shadow=False)

    # Кнопка в стиле аркадного интерфейса.
    panel((158, 320, 442, 390), outline=DEEP_PLUM, fill=PINK, radius=9, line=5)
    draw.rectangle((168, 330, 432, 380), fill=MINT)
    centered(337, "PRESS START", fit_font("PRESS START", 245, 27, 18), DEEP_PLUM, shadow=False)

    # Описание на тёмной плашке — читается на любом участке градиента.
    description = str(
        poster_data.get("description", "Большая ночь настольных игр!")
    ).strip()
    desc_font = fit_font(description, 450, 24, 16)
    words = description.split()
    lines, current = [], ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if draw.textlength(candidate, font=desc_font) <= 440:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    panel((55, 425, 545, 510), outline=PINK, fill=DEEP_PLUM, radius=12, line=3)
    y = 438 if len(lines) <= 1 else 430
    for line in lines[:2]:
        centered(y, line, fit_font(line, 450, 24, 16), CREAM, shadow=False)
        y += 32

    # Дата и место — две отдельные аккуратные карточки.
    date = str(poster_data.get("date", "Пятница")).strip()
    time = str(poster_data.get("time", "22:00")).strip()
    place = str(poster_data.get("place", "Игровой клуб")).strip()

    panel((62, 550, 538, 625), outline=MINT, fill=DEEP_PLUM, radius=13, line=3)
    date_time = f"{date}  •  {time}"
    centered(570, date_time, fit_font(date_time, 430, 25, 16), CREAM, shadow=False)

    panel((92, 645, 508, 710), outline=PINK, fill=DEEP_PLUM, radius=13, line=3)
    centered(663, place, fit_font(place, 370, 24, 15), MINT, shadow=False)

    # Нижняя декоративная линия и сердечки.
    draw.rectangle((135, 755, 465, 758), fill=PINK)
    hearts_total_width = 5 * 32 + 4 * 10
    heart_x = (width - hearts_total_width) // 2
    for i in range(5):
        heart(heart_x + i * 42, 790, 4)

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    image.save(output_path, format="PNG")
    return output_path



# ==========================================
# HORROR: КРОВАВАЯ АФИША
# ==========================================

def create_horror_poster(poster_data, output_path):
    output_path = _resolve_output_path(output_path)
    """Создаёт кинематографичную хоррор-афишу средствами Pillow."""

    template = get_template("horror")
    width = template["size"]["width"]
    height = template["size"]["height"]
    palette = template["palette"]
    image = Image.new("RGB", (width, height))
    pixels = image.load()

    # Глубокий чёрно-бордовый вертикальный градиент с красным свечением в центре.
    for y in range(height):
        for x in range(width):
            nx = (x - width * 0.50) / (width * 0.72)
            ny = (y - height * 0.48) / (height * 0.72)
            glow = max(0.0, 1.0 - (nx * nx + ny * ny) ** 0.5)
            vignette = min(1.0, ((x - width/2)**2 + (y-height/2)**2)**0.5 / 650)
            base = tuple(palette["background_base"])
            red = tuple(palette["background_glow"])
            amount = glow * 0.72
            pixels[x, y] = tuple(
                max(0, min(255, int(base[i] * (1-amount) + red[i] * amount - vignette * 5)))
                for i in range(3)
            )

    draw = ImageDraw.Draw(image, "RGBA")
    palette = get_template("horror")["palette"]
    rgba = lambda key: tuple(palette[key])
    rng = random.Random(666)

    # Шум/царапины на фоне.
    for _ in range(950):
        x, y = rng.randrange(width), rng.randrange(height)
        length = rng.randint(2, 22)
        shade = rng.choice([rgba("scratch_red_light"), rgba("scratch_red"), rgba("scratch_dark")])
        draw.line((x, y, x + rng.randint(-2, 2), y + length), fill=shade, width=1)

    # Кровавые брызги по периметру.
    for _ in range(95):
        x = rng.choice([rng.randint(12, 105), rng.randint(495, 588), rng.randint(20, 580)])
        y = rng.choice([rng.randint(25, 170), rng.randint(720, 870), rng.randint(180, 700)])
        r = rng.randint(2, 10)
        draw.ellipse((x-r, y-r, x+r, y+r), fill=(*palette["blood_splash"], rng.randint(90, 220)))
        if rng.random() < 0.35:
            draw.line((x, y+r, x+rng.randint(-5, 5), y+r+rng.randint(8, 28)),
                      fill=rgba("blood_spray_line"), width=rng.randint(1, 3))

    # Потёки крови, свисающие с верхнего края.
    for x in [48, 105, 178, 392, 470, 535, 565]:
        w = rng.randint(7, 19)
        length = rng.randint(35, 115)
        top = rng.randint(0, 22)
        draw.rounded_rectangle((x, top, x+w, top+length), radius=w//2,
                               fill=rgba("blood_top_drip"))
        draw.ellipse((x, top+length-5, x+w, top+length+8),
                     fill=rgba("blood_drip"))

    # Кровавые разводы внизу.
    for x in range(0, width, 5):
        if rng.random() < 0.24:
            length = rng.randint(5, 36)
            draw.line((x, height-1, x+rng.randint(-4, 4), height-length),
                      fill=rgba("blood_line"), width=rng.randint(1, 4))

    # Рваная двойная рамка.
    draw.rectangle((17, 17, width-17, height-17), outline=rgba("frame_outer"), width=2)
    draw.rectangle((25, 25, width-25, height-25), outline=rgba("frame_inner"), width=1)
    for _ in range(65):
        x = rng.choice([rng.randint(18, 38), rng.randint(width-38, width-18)])
        y = rng.randint(20, height-20)
        draw.line((x, y, x+rng.randint(-5, 5), y+rng.randint(2, 18)),
                  fill=rgba("frame_scratch"), width=1)

    # Шрифт: положи свой файл в fonts/Horror.ttf или fonts/horror.ttf.
    root = Path(__file__).resolve().parent.parent
    font_candidates = [
        root / "fonts" / "Horror.ttf",
        root / "fonts" / "horror.ttf",
        Path("C:/Windows/Fonts/impact.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"),
    ]
    font_path = next((p for p in font_candidates if p.exists()), None)

    def get_horror_font(size, text=""):
        text = str(text)
        has_cyrillic = any("\u0400" <= char <= "\u04ff" for char in text)

        if has_cyrillic:
            # Horror.ttf не поддерживает кириллицу. Для русского текста
            # используем обычный жирный шрифт, а не пиксельный PixelifySans.
            cyrillic_candidates = [
                Path("C:/Windows/Fonts/arialbd.ttf"),
                Path("C:/Windows/Fonts/arial.ttf"),
                Path("/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"),
                Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
            ]
            cyrillic_path = next((p for p in cyrillic_candidates if p.exists()), None)
            if cyrillic_path:
                return ImageFont.truetype(str(cyrillic_path), size)

        if font_path:
            return ImageFont.truetype(str(font_path), size)
        return ImageFont.load_default()

    def fit(text, max_width, start, minimum=18):
        size = start
        while size > minimum:
            f = get_horror_font(size, text)
            if draw.textbbox((0, 0), str(text), font=f)[2] <= max_width:
                return f
            size -= 2
        return get_horror_font(minimum, text)

    def centered(y, text, font, fill, shadow=True):
        text = str(text)
        box = draw.textbbox((0, 0), text, font=font, stroke_width=1)
        x = (width - (box[2]-box[0])) // 2 - box[0]
        if shadow:
            draw.text((x+4, y+5), text, font=font, fill=rgba("shadow"),
                      stroke_width=3, stroke_fill=rgba("shadow"))
        draw.text((x, y), text, font=font, fill=fill,
                  stroke_width=1, stroke_fill=rgba("text_stroke"))

    # Верхняя служебная строка.
    top_font = get_horror_font(15)
    centered(105, "A NIGHTMARE YOU CANNOT ESCAPE", top_font, (190, 150, 145, 230), False)
    draw.line((95, 137, 505, 137), fill=rgba("separator"), width=1)

    # Основной заголовок.
    title = str(poster_data.get("title", "НЕ ОГЛЯДЫВАЙСЯ")).strip().upper()
    title_font = fit(title, 520, 67, 28)
    centered(175, title, title_font, (218, 25, 42, 255))
    # Тонкие царапины поверх заголовка.
    for _ in range(28):
        x = rng.randint(55, 545)
        y = rng.randint(180, 265)
        draw.line((x, y, x+rng.randint(2, 20), y+rng.randint(-3, 3)),
                  fill=rgba("title_scratch"), width=1)

    subtitle = str(poster_data.get("subtitle", "THE NIGHT IS HUNGRY")).upper()
    centered(280, subtitle, fit(subtitle, 500, 22, 14), (190, 160, 155, 240), False)

    # Центральная тёмная зона с красным ореолом.
    draw.ellipse((105, 340, 495, 690), fill=rgba("center_glow"), outline=rgba("center_outline"), width=2)

    # ПЕНТАГРАММА
    cx, cy = 300, 510
    outer_radius = 137
    inner_radius = 52

    # Круг вокруг пентаграммы
    draw.ellipse(
        (cx-outer_radius-12, cy-outer_radius-12,
        cx+outer_radius+12, cy+outer_radius+12),
        outline=rgba("circle"),
        width=3
    )

    # Координаты пятиконечной звезды
    points = []
    for i in range(10):
        angle = math.radians(-90 + i * 36)
        radius = outer_radius if i % 2 == 0 else inner_radius
        x = cx + radius * math.cos(angle)
        y = cy + radius * math.sin(angle)
        points.append((int(x), int(y)))

    # Рисуем звезду поверх круга
    star_order = [0, 4, 8, 2, 6, 0]

    # Красное свечение
    for i in range(len(star_order)-1):
        p1 = points[star_order[i]]
        p2 = points[star_order[i+1]]
        draw.line((p1, p2), fill=rgba("pentagram_glow"), width=12)

    # Основные линии пентаграммы
    for i in range(len(star_order)-1):
        p1 = points[star_order[i]]
        p2 = points[star_order[i+1]]
        draw.line((p1, p2), fill=rgba("pentagram"), width=4)

    # Дополнительный внутренний круг
    draw.ellipse(
        (cx-outer_radius+15, cy-outer_radius+15,
        cx+outer_radius-15, cy+outer_radius-15),
        outline=rgba("inner_circle"),
        width=1
    )

    # Описание.
    description = str(poster_data.get("description", "КОГДА ПОГАСНЕТ СВЕТ — НЕ ДОВЕРЯЙ ТИШИНЕ")).strip()
    desc_font = fit(description, 490, 23, 15)
    desc_box = draw.textbbox((0, 0), description, font=desc_font)
    desc_w = desc_box[2] - desc_box[0]
    draw.rounded_rectangle((45, 700, 555, 755), radius=3, fill=rgba("description_background"),
                           outline=rgba("description_border"), width=1)
    draw.text(((width-desc_w)//2, 716), description, font=desc_font,
              fill=rgba("description_text"))

    # Дата, время и место.
    date = str(poster_data.get("date", "31 ОКТЯБРЯ")).upper()
    time = str(poster_data.get("time", "23:59"))
    place = str(poster_data.get("place", "МЕСТО НЕ УКАЗАНО")).upper()
    info_text = f"{date}  •  {time}"
    info_font = get_horror_font(20, info_text)
    centered(780, info_text, info_font, (205, 35, 48, 255), False)
    centered(815, place, fit(place, 480, 18, 13), (185, 165, 155, 255), False)

    # Финальная надпись и капли.
    centered(850, "NO ONE WILL HEAR YOU SCREAM", get_horror_font(13, "NO ONE WILL HEAR YOU SCREAM"),
             (115, 85, 85, 230), False)

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    image.save(output_path, format="PNG")
    return output_path


def create_secret_poster(poster_data, output_path="poster.png"):
    output_path = _resolve_output_path(output_path)
    """Создаёт афишу в стиле «Секретное досье»."""
    template = get_template("secret")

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


def create_poster(poster_data, output_path=None):
    """
    Выбирает оформление по полю poster_data["template"]
    и сохраняет готовую афишу.
    """
    if not isinstance(poster_data, dict):
        raise TypeError("poster_data должен быть словарём.")

    template_id = poster_data.get("template") or "secret"
    template = get_template(template_id)

    renderers = {
        "secret": create_secret_poster,
        "retro": create_retro_poster,
        "horror": create_horror_poster,
    }

    renderer = renderers.get(template["id"])
    if renderer is None:
        raise ValueError(
            f"Для шаблона '{template_id}' пока нет функции отрисовки."
        )

    return renderer(poster_data, output_path)


def save_to_gallery(poster_data, filename="poster.png"):
    """Создаёт PNG в projects/gallery и возвращает путь к нему."""
    safe_name = Path(filename).name
    if not safe_name.lower().endswith(".png"):
        safe_name += ".png"
    return create_poster(poster_data, GALLERY_DIR / safe_name)
