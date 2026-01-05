from sqlalchemy.orm import Session
from . import models, schemas

# fungsi buat nyari user berdasarkan email
def get_user_by_email(db: Session, email:str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate, hashed_password: str):
    
    
    # 1. buat objek Model (Database)
    # ambil data email dari schema, tapi passwordnya kita ambil yang udah di hash(di main.py)
    db_user =  models.User(
        email = user.email,
        hashed_password = hashed_password
    )

    # 3. masukkan ke db
    db.add(db_user)
    db.commit() # simpan perubahan
    db.refresh(db_user) # ambil data terbaru dari db (biar dapet IDnya)

    return db_user

# fungsi buat ngambil banyak user sekaligus (pake limit)
def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()


def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()



# fungsi update data 
def update_user(db: Session, user_id: int, update_data: dict):
    # 1. cari user
    db_user = db.query(models.User).filter(models.User.id == user_id).first()

    if db_user:
        # 2. update field yang dikirim (bisa email aja, password aja, atau semuanya)
        for key, value in update_data.items():
            setattr(db_user, key, value)

        db.commit()
        db.refresh(db_user)
    return db_user


def delete_user(db: Session, user_id: int):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user:
        db.delete(db_user)
        db.commit()
        return True
    return False



# fungsi buat items =====
def create_user_items(db: Session, item: schemas.ItemCreate, user_id: int):
    db_item = models.Item(**item.model_dump(), owner_id=user_id)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)

    return db_item

def get_items(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Item).offset(skip).limit(limit).all()

# AMBIL ITEM PUNYA USER TERTENTU
def get_user_items(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Item).filter(models.Item.owner_id == user_id).offset(skip).limit(limit).all()

def get_item_by_id(db: Session, item_id: int):
    return db.query(models.Item).filter(models.Item.id == item_id).first()

def update_item(db: Session, item_id: int, item_data: dict):
    # 1. cari user
    item_found = db.query(models.Item).filter(models.Item.id == item_id).first()

    if item_found:
        # 2. update field (bisa apa aja title/desc/or both)
        for key, value in item_data.items():
            setattr(item_found, key, value)

        db.commit()
        db.refresh(item_found)

    return item_found

def delete_item(db: Session, item_id: int):
    # 1. cari itemnya dulu
    item_found = get_item_by_id(db, item_id)

    if item_found:
        db.delete(item_found)
        db.commit()
        return True
    return False


