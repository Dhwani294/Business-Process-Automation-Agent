
from pydantic import BaseModel
from typing import List

class Node(BaseModel):
    id: str
    label: str

class Edge(BaseModel):
    from_node: str
    to_node: str

class Workflow(BaseModel):
    nodes: List[Node]
    edges: List[Edge]
    summary: str
