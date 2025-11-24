from pydantic import BaseModel
from typing import Optional, List


class RecipieBase(BaseModel):
    name:str
    description:str
    user_id:int
class Recipie (RecipieBase):
    class Config():
        orm_mode = True


class User(BaseModel):
    username:str
    email:str
    password:str

class ShowUser(BaseModel):
    username:str
    email:str
    recipie: List[Recipie]= []
    class config():
       orm_mode = True

class ShowRecipie(BaseModel):
   name:str
   description:str
   user_id : int
   class config():
       orm_mode = True

class login(BaseModel):
    username:str
    password:str

class token(BaseModel):
    access_token:str
    token_type:str

class TokenData(BaseModel):
    username: Optional[str] = None