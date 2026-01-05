from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from . import crud, models, utils
from .database import engine, get_db
from . import utils
from fastapi import Request
from fastapi .responses import JSONResponse
from .routers import users, items
from fastapi.middleware.cors import CORSMiddleware 


# ini yang bakal bikin tabelnya otomatis pas aplikasi jalan
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Survivor Note API",
    description="API untuk mengelola catatan pribadi dengan sistem keamanan JWT",
    version="1.0.0",
    contact={
        "name": "riri",
        "url" : "https://github.com/ri.ri",
    },
)


# === DAFTAR ALAMAT (DOMAIN) YANG BOLEH AKSES API GUA
# kalo masih belajar kasih "*" (semua)

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"], # boleh GET, POST, PUT, DELETE
    allow_headers=["*"] # BOLEH KIRIM HEADER APA AJA (TERMASUK TOKEN)
)



# ===== jaring pengaman untuk error 404 (gak ketemu)
@app.exception_handler(404)
async def custom_404_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=404,
        content={"message": "Waduh bro, yang lu cari gak ada disini!", "path": request.url.path}
    )

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    # di sini bisa log error-nya ke file kalo mau
    return JSONResponse(
        status_code=500,
        content={"message": "Aduh, server lagi pusing nich!. Coba cek lagi kodenya yaaaa ^_"}
    )


# ==== daftarin router
app.include_router(users.router)
app.include_router(items.router)

@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # 1. cari user berdasarkan email (OAuth2Form pake field 'username')
    user = crud.get_user_by_email(db=db, email=form_data.username)

    # 2. cek apaakah user ada dan passwordnya cocok
    if not user or not utils.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(400, "Email atau Password salah Bro!")
    
    # 3. kalo cocok, buatkan token
    access_token = utils.create_access_token(data={"sub": user.email}) # sub berarti subject (standar JWT untuk nyimpen identitas user)

    # 4. balikin tokennya
    return {"access_token": access_token, "token_type": "bearer"} # bearer tipe token paling umum, artinya "pembawa" token ini berhak dapet akses




@app.get("/")
def read_root():
    return {"yeeaaaa"}


"""NOTEEEE

MODEL (SQLALCHEMY) = Gimana data disimpen di database (data yang masuk ke database (model) / data yang keluar dari database (model))
SCHEMA (Pydantic) = Gimana data itu dikirim / diterima lewat API (data yang dikirim user ke server / data yang dikirim server ke user)

"""