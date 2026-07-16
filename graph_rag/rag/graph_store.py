import re
from neo4j import GraphDatabase
from config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD


def sanitize_relation(relation: str) -> str:
    relation = relation.upper().strip()
    relation = re.sub(r"[^A-Z0-9_]", "_", relation)
    relation = re.sub(r"_+", "_", relation)
    relation = relation.strip("_")
    return relation or "RELATED_TO"


class GraphStore:
    def __init__(self):
        self.driver = GraphDatabase.driver(
            NEO4J_URI,
            auth=(NEO4J_USER, NEO4J_PASSWORD)
        )

    def test_connection(self):
        self.driver.verify_connectivity()
        print("Neo4j Aura connection successful")

    def close(self):
        self.driver.close()

    def setup_constraints(self):
        query = """
        CREATE CONSTRAINT entity_name IF NOT EXISTS
        FOR (e:Entity)
        REQUIRE e.name IS UNIQUE
        """
        with self.driver.session() as session:
            session.run(query)

    def add_triple(self, subject: str, relation: str, object_: str, source_chunk: str):
        rel = sanitize_relation(relation)
        query = f"""
        MERGE (s:Entity {{name: $subject}})
        MERGE (o:Entity {{name: $object_}})
        MERGE (s)-[r:{rel}]->(o)
        ON CREATE SET r.source_chunk = $source_chunk
        """
        with self.driver.session() as session:
            session.run(
                query,
                subject=subject,
                object_=object_,
                source_chunk=source_chunk
            )

    def get_neighbors(self, entity_names, limit=10):
        query = """
        MATCH (s:Entity)-[r]->(o:Entity)
        WHERE s.name IN $names OR o.name IN $names
        RETURN s.name AS subject, type(r) AS relation, o.name AS object, r.source_chunk AS source_chunk
        LIMIT $limit
        """
        with self.driver.session() as session:
            result = session.run(query, names=entity_names, limit=limit)
            return [record.data() for record in result]