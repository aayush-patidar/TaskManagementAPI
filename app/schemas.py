from pydantic import BaseModel,EmailStr,Field
from datetime import datetime

class register(BaseModel):

    username:str
    email:EmailStr
    password:str=Field(max_length=12,min_length=6)
    is_active:bool=False

class registerrespo(BaseModel):
    id:int
    username:str
    created_at:datetime

