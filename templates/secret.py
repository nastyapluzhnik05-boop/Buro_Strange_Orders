# Шаблон афиши «Секретное досье»

TEMPLATE = {
    "name": "Секретное досье",
    "id": "secret",

    # Цвета шаблона
    "background": "#222936",
    "text_color": "#F5E6C8",
    "accent_color": "#C74747",

    # Дополнительные элементы оформления
    "decoration": {
        "top_label": "TOP SECRET",
        "bottom_label": "ДОСТУП ТОЛЬКО ПО ПРИГЛАШЕНИЯМ",
        "border": True,
    },

    # Размер будущей афиши
    "size": {
        "width": 600,
        "height": 900,
    },

    # Расположение текстовых элементов
    "positions": {
        "title": [50, 200],
        "description": [50, 400],
        "date": [50, 600],
        "place": [50, 680],
    }
}