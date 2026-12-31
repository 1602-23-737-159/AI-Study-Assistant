from pypdf import PdfReader
from io import BytesIO
import re


def extract_pages_from_pdf(file):

    pdf = PdfReader(BytesIO(file.read()))

    pages = []

    for page_number, page in enumerate(pdf.pages, start=1):

        page_text = page.extract_text() or ""

        if page_text.strip():
            pages.append({
                "page": page_number,
                "text": page_text
            })

    return pages


def split_pages_into_chunks(pages, chunk_size=1000, overlap=200):

    all_chunks = []

    for page in pages:

        text = re.sub(r'\s+', ' ', page["text"]).strip()

        if not text:
            continue

        sentences = re.split(r'(?<=[.!?])\s+', text)

        current_chunk = ""

        for sentence in sentences:

            if len(current_chunk) + len(sentence) > chunk_size:

                if current_chunk.strip():
                    all_chunks.append({
                        "text": current_chunk.strip(),
                        "page": page["page"]
                    })

                current_chunk = current_chunk[-overlap:] + " " + sentence

            else:
                current_chunk += " " + sentence

        if current_chunk.strip():
            all_chunks.append({
                "text": current_chunk.strip(),
                "page": page["page"]
            })

    return all_chunks
