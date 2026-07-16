from config import NEO4J_URI, NEO4J_USER
print("URI:", NEO4J_URI)
print("USER:", NEO4J_USER)

from rag.graph_store import GraphStore
graph = GraphStore()
graph.test_connection()
graph.close()