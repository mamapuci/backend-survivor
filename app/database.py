from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv() # load isi file .env


SQLALCHEMY_DATABASE_URL = os.getenv("SQLALCHEMY_DATABASE_URL")
# 2. engine: mesin penghubung ke database
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread" : False}
)

# 3. session: sesi unutk teransaksi data (tambah, hapus, edit)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Base: kelas induk untuk semua model database nanti
Base = declarative_base()

# Dependecy : fungsi buat buka tutup koneksi ke database
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

