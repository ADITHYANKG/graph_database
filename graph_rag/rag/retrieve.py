from rag.extractor import extract_query_entities

def retrieve_context(query, graph_store, vector_store, top_k_graph=10, top_k_vector=4):
    entities = extract_query_entities(query)
    graph_facts = graph_store.get_neighbors(entities, limit=top_k_graph)
    vector_hits = vector_store.search(query, top_k=top_k_vector)

    return {
        "entities": entities,
        "graph_facts": graph_facts,
        "vector_hits": vector_hits
    }