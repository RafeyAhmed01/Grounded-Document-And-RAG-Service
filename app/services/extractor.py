import pymupdf

def extract_pages(path_to_file: str) -> list[dict]:
    data = []
    with pymupdf.open(path_to_file) as doc:
        for page_number, page in enumerate(doc, start=1):
            text = page.get_text()
            data.append({"page_number": page_number, "content": text})
            print(data[0])
    return data

