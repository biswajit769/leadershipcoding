import os
from fastapi import APIRouter

DATA_DIR = "data"
PROGRESS_DIR = os.path.join(DATA_DIR, "progress")

router = APIRouter()

@router.get("/progress/{username}")
def get_progress(username: str):
    user_dir = os.path.join(PROGRESS_DIR, username)
    if not os.path.exists(user_dir):
        return {"reports": []}
    return {"reports": os.listdir(user_dir)}