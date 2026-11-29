from pydantic import BaseModel, field_validator, model_validator,computed_field
from typing import List, Dict, Optional

class User(BaseModel):
    username: str

    @field_validator('validator')
    # cls= class , v= validator
    def username_length(cls, v):
        if(len > 4):
            raise ValueError("Username must be of 4 character !"
            )
        return v


class SignUp(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode='after')
    def password_match(cls, values):
        if values.password != values.confirm_password:
            raise ValueError("Password do not matched")

        return values

class Product(BaseModel):

    price :str
    quantity: float

    @computed_field()
    @property
    def total_price(self):
        return self.price , self.quantity