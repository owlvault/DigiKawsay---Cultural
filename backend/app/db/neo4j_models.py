from .neo4j_client import get_neo4j_client

class GraphOperations:
    def __init__(self):
        self.client = get_neo4j_client()

    def create_aporte_node(self, aporte_id: int, user_pseudonym: str, ada_state_id: int):
        """
        Creates an Aporte node in Neo4j and a User node if it doesn't exist,
        then links them.
        """
        query = """
        MERGE (u:User {pseudonym: $user_pseudonym})
        MERGE (a:Aporte {id: $aporte_id})
        SET a.ada_state_id = $ada_state_id
        MERGE (u)-[:CONTRIBUTED]->(a)
        RETURN a
        """
        parameters = {
            "aporte_id": aporte_id,
            "user_pseudonym": user_pseudonym,
            "ada_state_id": ada_state_id
        }
        return self.client.execute_write(query, parameters)

    def extract_and_link_entities(self, aporte_id: int, entities: list, relationships: list):
        """
        Takes extracted entities from Gemini and links them to the Aporte.
        entities: [{'name': '...', 'type': '...'}, ...]
        relationships: [{'from': '...', 'to': '...', 'type': '...'}, ...]
        """
        for entity in entities:
            query = """
            MERGE (e:Entity {name: $name})
            SET e.type = $type
            WITH e
            MATCH (a:Aporte {id: $aporte_id})
            MERGE (a)-[:MENTIONS]->(e)
            """
            self.client.execute_write(query, {
                "name": entity.get("name"),
                "type": entity.get("type", "Concept"),
                "aporte_id": aporte_id
            })

        for rel in relationships:
            # Note: Parameterizing relationship types dynamically in Cypher is tricky,
            # using string formatting here but validating the relation type is advised.
            rel_type = rel.get("type", "RELATED_TO").upper().replace(" ", "_")
            query = f"""
            MATCH (e1:Entity {{name: $from_node}})
            MATCH (e2:Entity {{name: $to_node}})
            MERGE (e1)-[:{rel_type}]->(e2)
            """
            self.client.execute_write(query, {
                "from_node": rel.get("from"),
                "to_node": rel.get("to")
            })

    def get_autoridad_map(self):
        """
        Retrieves the nodes and their connectivity for the 'Mapa de Autoridad'.
        """
        query = """
        MATCH (n)-[r]->(m)
        RETURN 
            coalesce(n.name, n.pseudonym, 'Aporte ' + toString(n.id)) AS source_name, labels(n) AS source_labels,
            type(r) AS rel_type,
            coalesce(m.name, m.pseudonym, 'Aporte ' + toString(m.id)) AS target_name, labels(m) AS target_labels
        LIMIT 100
        """
        records = self.client.execute_read(query)
        edges = []
        for record in records:
            source = record["source_name"] or "Desconocido"
            target = record["target_name"] or "Desconocido"
            edges.append({
                "source": source,
                "source_labels": record["source_labels"],
                "target": target,
                "target_labels": record["target_labels"],
                "type": record["rel_type"]
            })
        return edges

graph_ops = GraphOperations()
