"""Единый каталог шаблонов для редактора и генератора."""

from .secret import TEMPLATE as SECRET_TEMPLATE
from .retro import TEMPLATE as RETRO_TEMPLATE
from .horror import TEMPLATE as HORROR_TEMPLATE

TEMPLATES = {
    "secret": SECRET_TEMPLATE,
    "retro": RETRO_TEMPLATE,
    "horror": HORROR_TEMPLATE,
}


def get_template(template_id):
    """Возвращает настройки шаблона по уникальному идентификатору."""
    if template_id not in TEMPLATES:
        raise ValueError(f"Шаблон '{template_id}' не найден. Доступны: {', '.join(TEMPLATES)}")
    template = TEMPLATES[template_id]
    if template.get("id") != template_id:
        raise ValueError(f"Идентификатор шаблона '{template_id}' не совпадает с TEMPLATE['id'].")
    return template


def validate_templates():
    """Проверяет общую структуру всех шаблонов и возвращает список ID."""
    required = {"name", "id", "palette", "decoration", "size", "positions"}
    for template_id, template in TEMPLATES.items():
        missing = required - set(template)
        if missing:
            raise ValueError(f"Шаблон {template_id}: отсутствуют поля {sorted(missing)}")
        if template["id"] != template_id:
            raise ValueError(f"Неверный id у шаблона {template_id}")
        size = template["size"]
        if not all(isinstance(size.get(k), int) and size[k] > 0 for k in ("width", "height")):
            raise ValueError(f"Неверный размер шаблона {template_id}")
        for element in ("title", "description", "date", "place"):
            pos = template["positions"].get(element)
            if not isinstance(pos, (list, tuple)) or len(pos) != 2:
                raise ValueError(f"Неверная позиция {element} в шаблоне {template_id}")
    return tuple(TEMPLATES)


validate_templates()
