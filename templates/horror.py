# Шаблон афиши «Ночная история»

TEMPLATE = {
    "name": "Ночная история",
    "id": "horror",

    # Цветовая палитра
    "background": "#171313",
    "text_color": "#F2E8E8",
    "accent_color": "#B32635",

    # Дополнительный цвет
    "secondary_color": "#6B2029",

    # Декоративные элементы
    "decoration": {
        "top_label": "AFTER DARK",
        "bottom_label": "DON'T BE AFRAID OF THE DARK",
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