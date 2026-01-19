from pydantic import BaseModel
from typing import List

class DailyEntry(BaseModel):
    day: int
    energy: int
    focus: int
    sleep: float
    avoidance: bool

class UserData(BaseModel):
    entries: List[DailyEntry]
