from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ProjectCreate(BaseModel):
    title: str
    description: str
    skills: Optional[str]
    slots: int = 1
    deadline: Optional[datetime]



class ProjectOut(BaseModel):
    id: int
    title: str
    description: str
    skills: Optional[str]
    slots: int
    deadline: Optional[datetime]
    is_open: bool
    owner_id: int
    class Config:
        from_attributes = True
