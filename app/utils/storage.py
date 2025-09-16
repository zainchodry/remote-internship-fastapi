import os
from fastapi import UploadFile
from uuid import uuid4



def save_file(upload_file: UploadFile, upload_dir: str) -> str:
    os.makedirs(upload_dir, exist_ok=True)
    ext = upload_file.filename.split(".")[-1]
    fname = f"{uuid4().hex}.{ext}"
    path = os.path.join(upload_dir, fname)
    with open(path, "wb") as f:
        f.write(upload_file.file.read())
    return path

