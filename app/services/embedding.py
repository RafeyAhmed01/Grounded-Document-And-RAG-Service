from google import genai
from google.genai import types

from app.core.config import settings
client = genai.Client(api_key=settings.google_api_key)

def embed_texts(list_of_strings: list[str], task_type) -> list[list[float]]:
    result = []

    call = client.models.embed_content(
        model=settings.embedding_model,
        contents=list_of_strings,
        config=types.EmbedContentConfig(task_type=task_type)
    )

    for embedding in call.embeddings:
        result.append(embedding.values)

    return result
