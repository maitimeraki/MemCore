from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class Entity(BaseModel):
    name: str = Field(description="The unique name of the entity")
    label: str = Field(description="The type of entity (e.g., Person, Project, City)")
    properties: Dict[str, Any] = Field(
        default_factory=dict, 
        description="Key-value pairs for entity attributes like age, budget, or role"
    )

class Relationship(BaseModel):
    source: str = Field(description="Name of the source entity")
    target: str = Field(description="Name of the target entity")
    type: str = Field(description="The relationship type (e.g., WORKS_ON, LOCATED_IN)")
    properties: Dict[str, Any] = Field(
        default_factory=dict, 
        description="Metadata for the link like 'since', 'weight', or 'status'"
    )

class MemoryExtractor(BaseModel):
    entities: List[Entity]
    relationships: List[Relationship]