from templates import get_template, TEMPLATES

print("Все доступные шаблоны:")

for template_id in TEMPLATES:
    template = get_template(template_id)
    print("-", template["name"])

print("\nПроверка выбора шаблона:")

selected = get_template("horror")
print("Выбран:", selected["name"])
print("Цвет фона:", selected["background"])