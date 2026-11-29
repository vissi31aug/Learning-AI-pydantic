from pydantic import BaseModel, Field, ValidationError
from typing import List, Dict, Optional

class Employee(BaseModel):

    id: int
    name: str = Field(..., min_length=3 , max_length= 10, description='Provide name', examples='Visha')
    department: Optional[str]='General'
    salary: float = Field(...,ge=10000)

emp1= {'id': 134, 'name': 'VK Kap Sg', 'salary':40000}

employee=Employee(**emp1)
print(employee)

