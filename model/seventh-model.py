from pydantic import BaseModel, Field, ValidationError,ConfigDict,field_serializer
from typing import List, Dict, Optional
from datetime import datetime


class Address(BaseModel):
    street: str
    city: str
    pin_code: str


class User(BaseModel):
    id: int
    name: str
    email: str
    is_active : bool = True
    created_date: datetime
    address: Address
    tags: List[str]=[]

    @field_serializer('created_date')
    def serialize_created_date(self, v: datetime) -> str:
        return v.strftime('%d-%m-%y %H:%M:%S')


user= User(

    id=20,
    name="Vishal",
    email="vk@gmail.com",
    is_active=True,
    created_date= datetime(2026, 6, 16, 15, 14),
    address= Address (
        street="Street",
        city="NY",
        pin_code="45"
    ),
    tags=["Elite","Student"]
)

#using-model_dump() --> dict 
python_dict=user.model_dump()
print(python_dict)

print("#################################################################")
#using model_dump_json()
json_str=user.model_dump_json
print(user)

