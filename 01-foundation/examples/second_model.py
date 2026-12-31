from pydantic import BaseModel

class AuthUser(BaseModel):
    username: str
    password: str 

user = AuthUser(username='muhammad.younus', password='securepassword123')
print(user)