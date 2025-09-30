from pydantic import BaseModel


class User(BaseModel):
    wa_id: str
    name: str
    age: int
    gender: str