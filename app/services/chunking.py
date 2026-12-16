import uuid

from app.core.config import settings
from app.services.extractor import extract_pages


def chunker(text: str, chunk_size: int, overlap: int) -> list[str]:
    if chunk_size <= overlap:
        raise ValueError("Overlap must be lesser than the chunk size.")
    splitted_text = text.split()
    pieces = []
    for i in range(0, len(splitted_text), chunk_size - overlap):
        piece = (splitted_text[i:i+chunk_size])
        sent = " ".join(piece)
        pieces.append(sent)
    return pieces

def chunk_pages(list_of_pages: list, chunk_size: int, chunk_overlap: int) -> list[dict]:
    results = []
    for page in list_of_pages:
        pieces = chunker(page["content"], chunk_size, chunk_overlap)
        for piece in pieces:
            results.append({"id": str(uuid.uuid4()), "page_number": page["page_number"], "text": piece})
    return results
