from poster.export import create_poster
from pathlib import Path


# Папка для тестовых афиш
Path("projects").mkdir(exist_ok=True)


# Тестовые данные
poster_data = {
    "title": "RETRO NIGHT",
    "description": "Большая ночь настольных игр!",
    "date": "Пятница",
    "time": "22:00",
    "place": "Игровой клуб",
    "template": "retro"
}


# Создаём пиксельную афишу
result = create_poster(
    poster_data,
    "projects/test_retro.png"
)


print("Афиша Retro создана!")
print("Файл:", result)


# Проверяем секретное досье
secret_data = {
    "title": "НОЧНАЯ ИГРА",
    "description": "Доступ только по приглашениям",
    "date": "Суббота",
    "time": "21:00",
    "place": "Штаб организаторов",
    "template": "secret"
}


result = create_poster(
    secret_data,
    "projects/test_secret.png"
)


print("Афиша Secret создана!")
print("Файл:", result)



# Проверяем хоррор-афишу
horror_data = {
    "title": "НЕ ОГЛЯДЫВАЙСЯ",
    "subtitle": "THE NIGHT IS HUNGRY",
    "description": "Когда погаснет свет — не доверяй тишине",
    "date": "31 ОКТЯБРЯ",
    "time": "23:59",
    "place": "Заброшенный кинотеатр",
    "template": "horror"
}


# Создаём хоррор-афишу
result = create_poster(
    horror_data,
    "projects/test_horror.png"
)


print("Афиша Horror создана!")
print("Файл:", result)