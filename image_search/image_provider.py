from io import BytesIO
from urllib.parse import quote
from urllib.request import urlopen

from PIL import Image


def generate_background(description, style="", colors=""):

    prompt = (
        f"{description}, "
        f"{style} style, "
        f"colors: {colors}, "
        "high quality poster background, "
        "no text, no letters"
    )

    url = (
        "https://image.pollinations.ai/prompt/"
        + quote(prompt)
        + "?width=576&height=768&nologo=true"
    )

    with urlopen(url, timeout=120) as response:
        image_bytes = response.read()

    image = Image.open(BytesIO(image_bytes)).convert("RGB")

    return image