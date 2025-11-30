from pydantic import BaseModel
from typing import List

class Component(BaseModel):
    id: str
    name: str
    team: str
    dependencies: List[str] = []
