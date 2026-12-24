from google import genai

client = genai.Client(api_key="")

def get_news():
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents="Привет! раскажи про последние новости в мире животных"
    )
    return response.text

def get_extinct():
    response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents="Привет! раскажи про виды которые вымерли за послений 100 лет"
    )
    return response.text
