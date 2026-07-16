import faiss
import pickle
import numpy as np
from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_EMBED_MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

class VectorStore:
    def __init__(self, dim=1536):
        self.dim = dim
        self.index = faiss.IndexFlatL2(dim)
        self.chunks = []

    def embed_texts(self, texts):
        response = client.embeddings.create(
            model=OPENAI_EMBED_MODEL,
            input=texts
        )
        vectors = [item.embedding for item in response.data]
        return np.array(vectors).astype("float32")

    def add_chunks(self, chunks):
        texts = [c["text"] for c in chunks]
        vectors = self.embed_texts(texts)
        self.index.add(vectors)
        self.chunks.extend(chunks)

    def search(self, query, top_k=4):
        qvec = self.embed_texts([query])
        distances, indices = self.index.search(qvec, top_k)
        results = []
        for idx in indices[0]:
            if idx < len(self.chunks):
                results.append(self.chunks[idx])
        return results

    def save(self, index_path="index/faiss.index", chunks_path="index/chunks.pkl"):
        faiss.write_index(self.index, index_path)
        with open(chunks_path, "wb") as f:
            pickle.dump(self.chunks, f)

    @classmethod
    def load(cls, index_path="index/faiss.index", chunks_path="index/chunks.pkl"):
        obj = cls()
        obj.index = faiss.read_index(index_path)
        with open(chunks_path, "rb") as f:
            obj.chunks = pickle.load(f)
        return obj