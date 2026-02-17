# Graph database (triple storage)
from config import Config
from typing import List
from extraction.triple_extractor import TripleExtractor


class GraphStore:
    def __init__(self):
        self.triple_extractor = TripleExtractor()
        self.config=Config()
        self.driver = self.config.driver
    def save_to_memory(self, user_input):
        """Step 2: Inject into Neo4j."""
        # We still store the raw text with an embedding for vector search
        try:
            self.embedding =  self.config.client.embeddings.create(
                input=user_input,
                model="llama3.2:latest"
            ).data[0].embedding

            triples = self.triple_extractor.extract_graph_data(user_input)

            with self.driver.session() as session:
                # 1. Create the Memory Node first and get its ID
                result = session.run("""
                    CREATE (m:Memory {text: $text, embedding: $vector, timestamp: datetime()}) 
                    RETURN id(m) as memory_id
                """, text=user_input, vector=self.embedding)
                memory_id = result.single()["memory_id"]

                # 2. Create the Knowledge Graph connections
                for ent in triples["entities"]:
                    # We use dynamic labels with a safe fallback
                    # It uses Cypher's SET += syntax, which merges the new properties into the existing node without overwriting what was already there.
                    label = ent.label.replace(" ", "") or "Entity"
                    # You should link the Memory node to the Entities it mentions.
                    session.run(f"""
                        MATCH (m:Memory) WHERE id(m) = $m_id
                        MERGE (e:{label} {{name: $name}})
                        SET e += $props
                        MERGE (m)-[:MENTIONS]->(e)
                    """, name=ent.name or "", props=ent.properties or "{}", m_id=memory_id)

                # 3. Upsert Relationships with Properties
                for rel in triples["relationships"]:
                    rel_type = rel.type.replace(" ", "_").upper()
                    session.run(f"""
                        MATCH (s {{name: $source}})
                        MATCH (o {{name: $target}})
                        MERGE (s)-[r:{rel_type}]->(o)
                        SET r += $props
                    """, source=rel.source, target=rel.target, props=rel.properties)
        except Exception as e:
            print(f"❌ An error occurred while saving to memory: {e}")

