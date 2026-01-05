from pydantic import BaseModel, EmailStr
from typing import Optional

# schema dasar (apa yang dibutuhin pas mau buat user atau liat data user)
class UserBase(BaseModel):
    email: str

# schema buat nerima input pas Register (butuh password)
class UserCreate(UserBase):
    password: str

# schema buat nampilin data user(GAK BOLEH LIAT PASSWORD)
class UserResponse(UserBase):
    id: int
    is_active: bool

    class Config: # biar bisa balik ke bentuk dict / json
        from_attributes = True # biar bisa baca dari ORM model


class UserUpdate(BaseModel):
    email: Optional[str] = None
    password: Optional[str] = None


# === SCHEMA UNTUK ITEM

class ItemBase(BaseModel):
    title: str
    description: Optional[str] = None

class ItemCreate(ItemBase):
    pass

class ItemUpdate(ItemBase):
    title: Optional[str] = None
    description: Optional[str] = None

class ItemResponse(ItemBase):
    id: int
    owner_id: int
    is_done: bool

    class Config:
        from_attributes = True

    
