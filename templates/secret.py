# Шаблон афиши «Секретное досье»

TEMPLATE = {
    "name": "Секретное досье",
    "id": "secret",
    "palette": {
        "background_top": "#171B17",
        "background_bottom": "#25291D",
        "gold": "#B5A16B",
        "light_gold": "#D5C69B",
        "muted_gold": "#756B4B",
        "panel": "#20251E",
        "white": "#E4DEC9",
    },
    "decoration": {
        "top_label": "TOP SECRET",
        "bottom_label": "ДОСТУП ТОЛЬКО ПО ПРИГЛАШЕНИЯМ",
        "border": True,
    },
    "size": {"width": 600, "height": 900},
    "positions": {
        "title": [50, 200],
        "description": [50, 400],
        "date": [50, 600],
        "place": [50, 680],
    },
}
