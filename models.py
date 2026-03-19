from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

    account = relationship("AccountModel", uselist=False, back_populates="user", cascade="all, delete-orphan")
    card = relationship("CardModel", uselist=False, back_populates="user", cascade="all, delete-orphan")


class AccountModel(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    number = Column(String, nullable=False)
    agency = Column(String, nullable=False)
    balance = Column(Float, default=0.0)
    limit = Column(Float, default=0.0)
    user_id = Column(Integer, ForeignKey("users.id"))

    user = relationship("UserModel", back_populates="account")


class CardModel(Base):
    __tablename__ = "cards"

    id = Column(Integer, primary_key=True, index=True)
    number = Column(String, nullable=False)
    limit = Column(Float, default=0.0)
    user_id = Column(Integer, ForeignKey("users.id"))

    user = relationship("UserModel", back_populates="card")

class NewsModel(Base):
    __tablename__ = "news"

    id = Column(Integer, primary_key=True, index=True)
    icon = Column(String, default="https://digitalinnovationone.github.oi/santander-dev-week-2023-api/icons/credit.svg")
    description = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))

    user = relationship("UserModel", back_populates="news")

class UserModel(Base):
    __tablename__ = "users"

    account = relationship("AccountModel", uselist=False, back_populates="user", cascade="all, delete-orphan")
    card = relationship("CardModel", uselist=False, back_populates="user", cascade="all, delete-orphan")
    news = relationship("NewsModel", back_populates="user", cascade="all, delete-orphan")
