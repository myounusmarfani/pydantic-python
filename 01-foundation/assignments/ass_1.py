## Pydantic Assignment - 1
## Assignment 1: Create a Pydantic model for a Application with the following fields:
### id: int
### name: str
### email: str
### is_active: bool

## Next: Create an instance of the Application model with sample data. 

from pydantic import BaseModel


class Application(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool



print(Application(id=1, name='MyApp', email='myapp@example.com', is_active=True).model_dump())