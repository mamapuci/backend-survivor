from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import crud, models, schemas, database, dependencies

router = APIRouter(
    prefix="/items",
    tags=["items"]
)


# ===== API UNTUK ITEMS
@router.post("/", response_model=schemas.ItemResponse)
def create_item_for_user(
    item: schemas.ItemCreate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(dependencies.get_current_user)
):
    return crud.create_user_items(db=db, item=item, user_id=current_user.id)



# @router.get("/items/", response_model=List[schemas.ItemResponse])
# def get_items(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
#     return crud.get_items(db, skip, limit)
# LIAT ITEM YANG DIPUNYAI OLEH USER AJA
@router.get("/", response_model=List[schemas.ItemResponse])
def read_my_items(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(dependencies.get_current_user)
):
    # panggil fungsi (crud) yang ngambil item punya user saat ini
    items = crud.get_user_items(db=db, user_id=current_user.id, skip=skip, limit=limit)
    return items

@router.get("/{item_id}", response_model=schemas.ItemResponse)
def get_item(item_id: int, db: Session = Depends(database.get_db)):
    item_found =  crud.get_item_by_id(db, item_id)
    if item_found is None:
        raise HTTPException(404, f"Bro! item dengan id: {item_id} tidak ditemukan!")
    return item_found

# @router.put("/items/{item_id}", response_model=schemas.ItemResponse)
# def update_item(item_id: int, item_data: schemas.ItemUpdate, db: Session = Depends(database.get_db)):
#     # exclude_unset=True -> biar cuman ngambil yang diisi user aja
#     update_dict = item_data.model_dump(exclude_unset=True)

#     # update data pake fungsi crud
#     update_item = crud.update_item(db=db, item_id=item_id, item_data=update_dict)

#     if not update_item:
#         raise HTTPException(404, f"Item dengan id:{item_id} tidak ditemukan")
    
#     return update_item

@router.put("/{item_id}", response_model=schemas.ItemResponse)
def update_my_item(item_id: int, item_data: schemas.ItemUpdate, db: Session = Depends(database.get_db), current_user: models.User = Depends(dependencies.get_current_user)):
    # 1. cek dulu item
    item_found = crud.get_item_by_id(db, item_id)

    if item_found is None:
        raise HTTPException(404, f"sori bro, item dengan id: {item_id} gak ada!")
    
    # 2. kalo ada cek id owner sama id current_user
    if item_found.owner_id != current_user.id:
        raise HTTPException(403, f"wah maaf bro, item ini bukan punya lo!")
    
    # 3. kalo lolos update data
    update_dict = item_data.model_dump(exclude_unset=True)

    update_data = crud.update_item(db=db, item_id=item_id, item_data=update_dict)

    if not update_data:
        raise HTTPException(404, f"i dont know what this line code means :(")
    
    return update_data

# @router.delete("/items/{item_id}")
# def delete_item(item_id: int, db: Session = Depends(database.get_db), current_user: models.User = Depends(get_current_user)):
#     # 1. cari itemnya dulu
#     item_found = crud.get_item_by_id(db, item_id)
#     success = crud.delete_item(db, item_id)
#     if not success:
#         raise HTTPException(404, f"item dengan id:{item_id} tidak ditemukan bro!")
#     return {"message": f"sip! item dengan id:{item_id} telah dihapus!"}


@router.delete("/{item_id}")
def delete_my_item(
    item_id: int,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(dependencies.get_current_user)
):
    # 1. cari dulu itemnya
    item_found = crud.get_item_by_id(db, item_id)

    if item_found is None:
        raise HTTPException(404, f"item dengan id: {item_id} gak ada bro!")
    
    # 2. kalo ada cek apakah owner_id (item) sama dengan id_user yang lagi login
    if item_found.owner_id != current_user.id:
        raise HTTPException(403, f"waduh bro dosa lo ngapus barang yang bukan punya lo!")
    
    # 3. kalo sama idnya apus
    crud.delete_item(db=db, item_id=item_id)
    return {"message": f"Item dengan id:{item_id} sudah ghoib!"}
