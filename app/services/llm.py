from google import genai
from google.genai import types

from app.core.config import FALLBACK_MESSAGE, settings

client = genai.Client(api_key=settings.google_api_key)

SYSTEM_INSTRUCTIONS=("Answer the user question using ONLY "
"the context provided below. If the answer cannot be directly deduced from "
"the text, Do not use outside knowledge and return NOT_FOUND")

def generate_answer(question: str, list_of_chunk_texts: list[str]) -> str:
    query = f'Context: {"\n  --- \n".join(list_of_chunk_texts)} \n Question: {question}'
    response = client.models.generate_content(
        model=settings.llm_model,
        contents=query,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTIONS,
            temperature=0.0,
            )
        )
    if not response.text or response.text.strip() == "NOT_FOUND":
        return FALLBACK_MESSAGE
    return response.text.strip()
