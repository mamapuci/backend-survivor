from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from typing import List
from .. import crud, models, schemas, utils, database, dependencies


router = APIRouter(
    prefix="/users",
    tags=["users"]
)


@router.get("/users/me", response_model=schemas.UserResponse)
def read_users_me(current_user: models.User = Depends(dependencies.get_current_user)):
    # gak perlu narik DB lagi, karena get_current_user udah nyarrin buat kita
    return current_user


@router.post("/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    # 1. cek dulu, apa emailnya udah ada yang make
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(400, detail="Emailnya udah dipake bro!")
    
    # pake fungsi hash
    hashed_pwd = utils.hash_password(user.password)

    return crud.create_user(db=db, user=user, hashed_password=hashed_pwd)

@router.get("/", response_model=List[schemas.UserResponse])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    users = crud.get_users(db=db, skip=skip, limit=limit)
    return users

@router.get("/{user_id}", response_model=schemas.UserResponse)
def read_user(user_id: int, db: Session = Depends(database.get_db)):
    db_user = crud.get_user_by_id(db=db, user_id=user_id)
    if db_user is None:
        raise HTTPException(404, f"sori bro! akun dengan id: {user_id} tidak ditemukan")
    return db_user


@router.put("/{user_id}", response_model=schemas.UserResponse)
def update_user(user_id: int, user_data: schemas.UserUpdate, db: Session = Depends(database.get_db)):
    # .dict(exclude_unset=True): ngambil data yang diisi user aja
    update_dict = user_data.model_dump(exclude_unset=True)

    # logic tambahan: kalo ada password, tambahin dummy sbelum di hash
    if "password" in update_dict:
        update_dict["hashed_password"] = update_dict.pop("password") + "fakehashbro"

    db_user = crud.update_user(db=db, user_id=user_id, update_data=update_dict)
    
    if not db_user:
        raise HTTPException(404, f"User dengan id:{user_id} gak ada bro")
    return db_user


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(database.get_db)):
    success = crud.delete_user(db=db, user_id=user_id)
    if not success:
        raise HTTPException(404, f"Yah bro, user dengan id: {user_id} gak ada bro")
    return {"message": f"Mantap user dengan id: {user_id} telah dihapus"}
