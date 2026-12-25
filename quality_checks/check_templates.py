
from pathlib import Path
from PIL import Image
from poster.export import create_poster
from templates import get_template

output_dir = Path(__file__).parent / "template_outputs"
output_dir.mkdir(exist_ok=True)

cases = {
    "normal": {
        "title": "Вечер настольных игр",
        "description": "Приглашаем всех любителей настольных игр."
    },
    "long": {
        "title": "Большой международный фестиваль настольных игр и развлечений для всей семьи",
        "description": (
            "Приглашаем всех желающих принять участие "
            "в увлекательном фестивале настольных игр. "
            "В программе конкурсы, мастер-классы, "
            "тематические мероприятия, командные соревнования "
            "и множество интересных развлечений."
        )
    }
}

for template_id in ("secret", "retro", "horror"):
    for case_name, case_data in cases.items():
        poster_data = {
            "template": template_id,
            "title": case_data["title"],
            "description": case_data["description"],
            "subtitle": "Приглашаем всех желающих",
            "date": "28 декабря",
            "time": "18:00",
            "place": "Игровой клуб"
        }

        output_path = output_dir / f"{template_id}_{case_name}.png"

        try:
            create_poster(poster_data, output_path)

            template = get_template(template_id)
            expected_size = (
                template["size"]["width"],
                template["size"]["height"]
            )

            with Image.open(output_path) as image:
                assert image.format == "PNG"
                assert image.size == expected_size
                image.verify()

            print(f"PASS: {template_id} / {case_name}")

        except Exception as error:
            print(f"FAIL: {template_id} / {case_name}: {error}")
