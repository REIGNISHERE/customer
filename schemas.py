from pydantic import BaseModel
from typing import Optional

class CustomerOut(BaseModel):
    id: int
    name: str
    city: str
    email: str

    class Config:
        from_attributes = True