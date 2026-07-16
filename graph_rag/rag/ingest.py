from pathlib import Path
from rag.utils import clean_text

def load_documents(data_dir="data"):
    docs = []
    for path in Path(data_dir).glob("*.txt"):
        content = path.read_text(encoding="utf-8")
        docs.append({
            "source": str(path),
            "text": clean_text(content)
        })
    return docs