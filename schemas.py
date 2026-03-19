from pydantic import BaseModel
from typing import List, Optional


class Message(BaseModel):
    id: int
    name: str
    account: Optional['Account'] = None
    card: Optional['Card'] = None


class Account(BaseModel):
    number: str
    agency: str
    balance: float
    limit: float


class Card(BaseModel):
    number: str
    limit: float


class UserBase(BaseModel):
    name: str


class UserCreate(UserBase):
    id: Optional[int] = None
    account: Optional[Account] = None
    card: Optional[Card] = None


class News(BaseModel):
    id: Optional[int] = None
    icon: str
    description: str

    class Config:
        from_attributes = True


class User(UserBase):
    id: int
    account: Optional[Account] = None
    card: Optional[Card] = None
    news: List[News] = []

    class Config:
        from_attributes = True


# in-memory "database" para simulação
USERS: List[User] = [
    User(id=1, name="User 1"),
    User(id=2, name="User 2"),
]
