from pydantic import BaseModel
from typing import Optional

class CustomerOut(BaseModel):
    name: str
    city: str

    class Config:
        from_attributes = True