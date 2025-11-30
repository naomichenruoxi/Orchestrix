from pydantic import BaseModel
from typing import List

class Task(BaseModel):
    id: str
    title: str
    team: str
    status: str
    due_date: str
    depends_on: List[str] = []
    blocks: List[str] = []