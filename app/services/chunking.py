import uuid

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

def chunk_pages(file_name, list_of_pages: list, chunk_size: int, chunk_overlap: int) -> list[dict]:
    results = []
    for page in list_of_pages:
        pieces = chunker(page["content"], chunk_size, chunk_overlap)
        for i, piece in enumerate(pieces):
            name = file_name + "-" + str(page["page_number"]) + str(i)
            results.append({"chunk_id": uuid.uuid5(uuid.NAMESPACE_DNS, name), "page_number": page["page_number"], "text": piece})
    return results
