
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
