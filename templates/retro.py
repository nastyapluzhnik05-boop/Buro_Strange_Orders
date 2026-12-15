# Шаблон афиши «Ретро-пиксельная вечеринка»

TEMPLATE = {
    "name": "Ретро-пиксельная вечеринка",
    "id": "retro",

    # Цветовая палитра
    "background": "#290078",
    "text_color": "#E8F5FF",
    "accent_color": "#FF69B4",

    # Дополнительные цвета
    "secondary_color": "#50E2C0",
    "yellow_color": "#FFE45C",

    # Декоративные элементы
    "decoration": {
        "top_label": "PIXEL WORLD",
        "bottom_label": "PRESS START TO PLAY",
        "border": True,
        "shapes": True,
    },

    # Размер афиши
    "size": {
        "width": 600,
        "height": 900,
    },

    # Расположение элементов
    "positions": {
        "title": [50, 200],
        "description": [50, 400],
        "date": [50, 600],
        "place": [50, 680],
    }
}