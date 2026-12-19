REQUIRED_FIELDS = [
    "title",
    "description",
    "date",
    "time",
    "place"
]

def create_poster_data():
    return {
        "title": "",
        "description": "",
        "date": "",
        "time": "",
        "place": "",
        "audience": "",
        "style": "",
        "font_mood": "",
        "colors": "",
        "image_description": "",
        "template": "secret"
    }


def update_poster_data(old_data, new_data):
    for key, value in new_data.items():
        if key in old_data and value not in (None, ""):
            old_data[key] = value

    return old_data

def get_missing_fields(poster_data):
    missing = []

    for field in REQUIRED_FIELDS:
        if not poster_data.get(field):
            missing.append(field)

    return missing
