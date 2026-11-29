from pydantic import BaseModel, EmailStr
from fastapi import Depends, FastAPI

app= FastAPI()

class UserSignUp(BaseModel):
    username: str
    email: EmailStr
    password: str

class Settings(BaseModel):
    app_name: str = "FAST-PYDENNT"
    admin_email: str = "admin@gmail.com"

def get_setting():
    return Settings

@app.post('/signup')
def singnup(user: UserSignUp):
    return {'message': f'User {user.username} singnup successfully'}

@app.get('/settings')
def get_setting_endpoint(settings: Settings = Depends(get_setting)): 
    return settings