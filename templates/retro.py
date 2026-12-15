# Шаблон афиши «Ретро-пиксельная вечеринка»

TEMPLATE = {
    "name": "Ретро-пиксельная вечеринка",
    "id": "retro",
    "palette": {
        "black_plum": "#241044",
        "deep_plum": "#32145B",
        "deeper_plum": "#29104D",
        "lavender_top": "#8E55CF",
        "lavender_bottom": "#C17BE5",
        "lavender_light": "#DDBCF8",
        "mint": "#65E6CC",
        "pink": "#FF79C8",
        "yellow": "#FFE66D",
        "cream": "#FFF4DF",
        "cloud": "#E8CCFF",
        "cloud_shade": "#B88BEA",
        "gradient_stops": [
            [0.00, [91, 39, 181]],
            [0.42, [133, 69, 204]],
            [0.72, [174, 103, 222]],
            [1.00, [224, 132, 235]],
        ],
    },
    "decoration": {
        "top_label": "PIXEL WORLD",
        "bottom_label": "PRESS START TO PLAY",
        "border": True,
        "shapes": True,
    },
    "size": {"width": 600, "height": 900},
    "positions": {
        "title": [50, 200],
        "description": [50, 400],
        "date": [50, 600],
        "place": [50, 680],
    },
}
