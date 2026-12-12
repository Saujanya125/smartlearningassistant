
import re

def clean_text(text):
    """Remove unnecessary spaces and blank lines."""
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def split_into_chunks(text, chunk_size=4000):
    """Split long study material into smaller chunks."""
    text = clean_text(text)

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    return chunks
