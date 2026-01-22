from fastapi import APIRouter, UploadFile, File
from app.rag.ingest import ingest_pdf
import shutil, os

router = APIRouter()

@router.post("/upload/{user_id}")
def upload(user_id: str, file: UploadFile = File(...)):
    path = f"uploads/{file.filename}"
    os.makedirs("uploads", exist_ok=True)
    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    ingest_pdf(path, user_id)
    return {"msg": "Document processed"}
