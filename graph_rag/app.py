import os
from tqdm import tqdm

from config import CHUNK_SIZE, CHUNK_OVERLAP, TOP_K_GRAPH, TOP_K_VECTOR
from rag.ingest import load_documents
from rag.chunking import chunk_documents
from rag.extractor import extract_triples

from rag.vector_store import VectorStore
from rag.retrieve import retrieve_context
from rag.answer import answer_query
from rag.graph_store import GraphStore


def build_pipeline():
    os.makedirs("index", exist_ok=True)

    print("Loading documents...")
    docs = load_documents("data")

    print("Chunking documents...")
    chunks = chunk_documents(docs, CHUNK_SIZE, CHUNK_OVERLAP)

    print("Setting up graph store...")
    graph = GraphStore()
    graph.setup_constraints()

    print("Extracting triples and storing in Neo4j...")
    for chunk in tqdm(chunks):
        try:
            triples = extract_triples(chunk["text"])
            for triple in triples:
                subject = triple["subject"].strip()
                relation = triple["relation"].strip().lower()
                object_ = triple["object"].strip()

                if subject and relation and object_:
                    graph.add_triple(subject, relation, object_, chunk["chunk_id"])
        except Exception as e:
            print(f"Triple extraction failed for {chunk['chunk_id']}: {e}")

    print("Building vector index...")
    vector_store = VectorStore()
    vector_store.add_chunks(chunks)
    vector_store.save()

    graph.close()
    print("Build complete.")

def run_query(query: str):
    graph = GraphStore()
    vector_store = VectorStore.load()

    ctx = retrieve_context(
        query=query,
        graph_store=graph,
        vector_store=vector_store,
        top_k_graph=TOP_K_GRAPH,
        top_k_vector=TOP_K_VECTOR
    )

    answer = answer_query(query, ctx)
    print("\n=== ANSWER ===")
    print(answer)

    print("\n=== RETRIEVED GRAPH FACTS ===")
    for fact in ctx["graph_facts"]:
        print(fact)

    print("\n=== RETRIEVED CHUNKS ===")
    for chunk in ctx["vector_hits"]:
        print(chunk["chunk_id"], chunk["text"][:200])

    graph.close()

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["build", "query"], required=True)
    parser.add_argument("--query", type=str, default=None)

    args = parser.parse_args()

    if args.mode == "build":
        build_pipeline()
    elif args.mode == "query":
        if not args.query:
            raise ValueError("Provide --query for query mode")
        run_query(args.query)