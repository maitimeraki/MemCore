# Extract triples from text

import json
from typing import List, Any
from config import Config
from models.memory import  MemoryExtractor 

# Define OpenAI client with Ollama API
# client = OpenAI(
#     base_url='http://localhost:11434/v1',
#     api_key='ollama',  # required, but unused
# )

class TripleExtractor:
    def __init__(self):
        self.config=Config()
        self.client =self.config.client
        # Initialize Neo4j driver (adjust URI and credentials as needed)
        self.driver = self.config.driver

    def extract_graph_data(self, user_input: str) -> dict:
        """
        Stabilized extraction using OpenAI Structured Outputs.
        Guarantees a list of entities every time.
        """
        completion =  self.client.beta.chat.completions.parse(
            model="llama3.2:latest",  # Must use a model that supports structured outputs (gpt-4o-2024-08-06 or later)
            messages=[
                {"role": "system", "content": "Extract entities and relationships as triples."},
                {"role": "user", "content": user_input}
            ],
            response_format=MemoryExtractor, # Pass the Pydantic class here
        )

        # Access the parsed object directly (no json.loads required!)
        extraction = completion.choices[0].message.parsed
        
        if extraction is None:
            # This handles cases where the model refuses for safety/policy reasons
            return {}
            
        return {"entities": extraction.entities, "relationships": extraction.relationships}
    
    
if __name__ == "__main__":
    triple_extractor = TripleExtractor()
    extracted_triples = triple_extractor.extract_graph_data("I love riding my bike in the park with friends. But I also enjoy hiking in the mountains during the weekends.")
    print("Extracted Triples:", extracted_triples)