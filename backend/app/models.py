from pydantic import BaseModel

class User(BaseModel):
    email: str
    password: str

class ChatQuery(BaseModel):
    query: str
