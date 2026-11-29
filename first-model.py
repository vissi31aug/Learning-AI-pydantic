from pydantic import BaseModel, Field, ValidationError

class User(BaseModel):

    id: int 
    name: str
    is_active: bool

input_data={'id':101 , 'name': "Vishal", "is_active":True}

user= User(**input_data)

print(user)