import os

from logic import client

IMAGES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
IMAGE_MODEL = "gemini-3.1-flash-lite-image"  # платная модель

PROMPTS = {
    "start": "Живописная дикая природа: лес, река и животные на рассвете, без текста",
    "news": "Иллюстрация к новостям о мире животных: разные дикие животные, без текста",
    "topics": "Планета Земля и экология: ледники, океан и лес, без текста",
    "about": "Человек бережно держит росток на фоне природы, без текста",
    "extinct": "Вымершие животные: дронт, тасманийский волк и странствующий голубь, без текста",
}


def find_image(name):
    for ext in ("png", "jpg", "jpeg"):
        path = os.path.join(IMAGES_DIR, f"{name}.{ext}")
        if os.path.exists(path):
            return path
    return None


def generate_image(name):
    response = client.models.generate_content(model=IMAGE_MODEL, contents=PROMPTS[name])
    for part in response.candidates[0].content.parts:
        if part.inline_data:
            ext = "png" if part.inline_data.mime_type == "image/png" else "jpg"
            os.makedirs(IMAGES_DIR, exist_ok=True)
            path = os.path.join(IMAGES_DIR, f"{name}.{ext}")
            with open(path, "wb") as file:
                file.write(part.inline_data.data)
            return path
    return None


def send_picture(bot, chat_id, name):
    """Отправляет картинку раздела. Если не получилось, бот работает дальше без неё."""
    try:
        path = find_image(name) or generate_image(name)
        if path:
            with open(path, "rb") as photo:
                bot.send_photo(chat_id, photo)
    except Exception as error:
        print(f"Не удалось отправить картинку '{name}': {error}")
