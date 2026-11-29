from pydantic import BaseModel, Field, ValidationError
from typing import List, Dict, Optional

class Address(BaseModel):
    street: str
    city: str
    postal_code: str

class User(BaseModel):
    id: int
    name: str
    address: Address

class Comments(BaseModel):
    id: int
    content: str
    replies: Optional[List['Comments']]=None
Comments.model_rebuild()

address= Address(
    street="Road 1",
    city="PAT",
    postal_code= "090"
)

user=User(
    id= 200,
    name="KP",
    address=address
)

comments=Comments(
    id=300,
    content="This is pdantic tutorial",
    replies= [
        Comments(id=1, content="Hi hi"),
        Comments(id=2, content="HELLO!! how are you")
        ]
)