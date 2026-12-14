from .secret import TEMPLATE as SECRET_TEMPLATE
from .retro import TEMPLATE as RETRO_TEMPLATE
from .horror import TEMPLATE as HORROR_TEMPLATE


# Общий список всех шаблонов
TEMPLATES = {
    "secret": SECRET_TEMPLATE,
    "retro": RETRO_TEMPLATE,
    "horror": HORROR_TEMPLATE,
}


def get_template(template_id):
    """Возвращает шаблон по его идентификатору."""
    if template_id not in TEMPLATES:
        raise ValueError(f"Шаблон '{template_id}' не найден.")

    return TEMPLATES[template_id]