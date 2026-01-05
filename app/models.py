from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from .database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True) # uniqe: biar email ga boleh sama
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)

    # RELASI: User bisa punya banyak items
    items = relationship("Item", back_populates="owner")

class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, index=True)
    is_done = Column(Boolean, default=False)
    owner_id = Column(Integer, ForeignKey("users.id")) 

    # RELASI: Item ini punya siapa?
    owner = relationship("User", back_populates="items")

