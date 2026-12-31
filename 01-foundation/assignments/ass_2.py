## Pydantic Assignment - 2

from pydantic import BaseModel, Field
from typing import List, Optional, Any, Literal, Union
import time

## Agentic Application Simulation
#### The Agent will take the inputs: id, name, email and password 
### Then Agent will save them in a database (simulated here with a list) and return the saved data. 

class UserData(BaseModel):
    id: int 
    name: str
    email: str
    password: str 

class OutputData(BaseModel):
    status: Literal["success", "failure"]
    message: str
    data: Optional[dict] = None

def save_user_data(user_data: UserData) -> dict:
    time.sleep(1)  # Simulate some processing time
    print("Getting Ready Agent...")
    time.sleep(1)  # Simulate some processing time
    print("Saving User Data...")
    time.sleep(2)  # Simulate some processing time
    # Simulate saving to a database (here we just return the data)
    saved_data = user_data.model_dump()
    print("User Data Saved Successfully!")
    return OutputData(status="success", message="User data saved successfully", data=saved_data)

sample_user = UserData(id=1, name="John Doe", email="john.doe@example.com", password="securepassword")

saved_user_data = save_user_data(sample_user)
print(saved_user_data)
