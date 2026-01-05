from fastapi import Depends, HTTPException, status
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from . import database, crud, models, utils
from fastapi.security import OAuth2PasswordBearer


# ----- AUTHORIZE

# 1. KASIH TAU FASTAPI DIMANA USER HARUS SETOR TOKENNYA
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_current_user(db: Session = Depends(database.get_db), token: str = Depends(oauth2_scheme)):
    credential_exception = HTTPException(
        status_code=401,
        detail="Token gak valid bro. Login dulu sana",
        headers={"WWW-Authenticate": "Bearer"}
    )
    try:
        # 2. Bongkar tokennya pake SECRET_KEY
        payload = jwt.decode(token, utils.SECRET_KEY, algorithms=[utils.ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credential_exception
    except JWTError:
        raise credential_exception
    
    # 3. cari user-nya didatabase berdasarkan email dari token
    user = crud.get_user_by_email(db= db, email=email)
    if user is None:
        raise credential_exception
    
    return user