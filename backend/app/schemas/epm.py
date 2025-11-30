from pydantic import BaseModel
from typing import List, Optional

class AskEPMRequest(BaseModel):
    question: str

class AskEPMResponse(BaseModel):
    answer: str

class StatusChange(BaseModel):
    task: str
    from_status: Optional[str]
    to_status: str

class DailyStatus(BaseModel):
    report_path: str
    summary: str
    changes: List[StatusChange] = []
