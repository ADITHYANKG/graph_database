def chunk_text(text: str, chunk_size: int = 700, overlap: int = 100):
    chunks = []
    start = 0
    n = len(text)

    while start < n:
        end = min(start + chunk_size, n)
        chunk = text[start:end]
        chunks.append(chunk)
        if end == n:
            break
        start = end - overlap

    return chunks

def chunk_documents(documents, chunk_size=700, overlap=100):
    all_chunks = []
    chunk_id = 0

    for doc in documents:
        chunks = chunk_text(doc["text"], chunk_size, overlap)
        for c in chunks:
            all_chunks.append({
                "chunk_id": f"chunk_{chunk_id}",
                "source": doc["source"],
                "text": c
            })
            chunk_id += 1

    return all_chunks