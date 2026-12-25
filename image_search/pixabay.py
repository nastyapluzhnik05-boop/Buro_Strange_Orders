import os
import json
import time

from pathlib import Path
from io import BytesIO
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from dotenv import load_dotenv

from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")
API_KEY = os.getenv("PIXABAY_API_KEY")

CACHE_FILE = PROJECT_ROOT / "projects" / "pixabay_cache.json"

CACHE_TIME = 24 * 60 * 60


def read_cache():
    if not CACHE_FILE.exists():
        return {}

    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}


def save_cache(cache):
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(CACHE_FILE, "w", encoding="utf-8") as file:
        json.dump(cache, file, ensure_ascii=False, indent=2)


def search_images(query, per_page=6):
    """Ищет изображения через Pixabay API."""

    if not API_KEY:
        raise RuntimeError(
            "Не задан ключ PIXABAY_API_KEY."
        )

    query = query.strip()

    if not query:
        return []

    cache = read_cache()
    cache_key = query.casefold()

    cached = cache.get(cache_key)

    # Используем сохранённые результаты не дольше 24 часов
    if cached:
        if time.time() - cached["timestamp"] < CACHE_TIME:
            return cached["results"]

    params = {
        "key": API_KEY,
        "q": query,
        "lang": "ru",
        "image_type": "all",
        "orientation": "vertical",
        "safesearch": "true",
        "per_page": per_page
    }

    url = "https://pixabay.com/api/?" + urlencode(params)

    request = Request(
        url,
        headers={"User-Agent": "BuroStrangeOrders/1.0"}
    )

    with urlopen(request, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))

    results = []

    for item in data.get("hits", []):
        results.append({
            "preview_url": item.get("previewURL"),
            "image_url": item.get("webformatURL"),
            "page_url": item.get("pageURL"),
            "author": item.get("user", "Pixabay"),
            "tags": item.get("tags", "")
        })

    cache[cache_key] = {
        "timestamp": time.time(),
        "results": results
    }

    save_cache(cache)

    return results


def load_image_from_memory(url):
    """Получает картинку, не сохраняя отдельный файл."""

    request = Request(
        url,
        headers={"User-Agent": "BuroStrangeOrders/1.0"}
    )

    with urlopen(request, timeout=30) as response:
        image_bytes = response.read()

    image = Image.open(BytesIO(image_bytes)).convert("RGB")

    return image