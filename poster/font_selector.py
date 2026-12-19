FONT_MOODS = {
    "playful": [
        "Comic Sans MS",
        "Chalkboard",
        "Trebuchet MS",
        "Arial"
    ],
    "bold": [
        "Impact",
        "Arial Black",
        "Franklin Gothic Medium",
        "Arial"
    ],
    "handwritten": [
        "Segoe Print",
        "Segoe Script",
        "Comic Sans MS",
        "Georgia"
    ],
    "elegant": [
        "Garamond",
        "Palatino Linotype",
        "Georgia",
        "Times New Roman"
    ],
    "retro": [
        "Rockwell",
        "Courier New",
        "Georgia",
        "Arial"
    ],
    "neutral": [
        "Arial",
        "Segoe UI",
        "Calibri"
    ]
}


def choose_font_family(font_mood, available_fonts):
    """Выбирает реально установленный шрифт."""

    available = {
        font.casefold(): font
        for font in available_fonts
    }

    candidates = FONT_MOODS.get(
        font_mood,
        FONT_MOODS["neutral"]
    )

    for candidate in candidates:
        if candidate.casefold() in available:
            return available[candidate.casefold()]

    return "Arial" if "arial" in available else next(iter(available_fonts))