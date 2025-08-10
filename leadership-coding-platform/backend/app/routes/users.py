import os
import json
from fastapi import APIRouter, Form
from fastapi.responses import JSONResponse

DATA_DIR = "data"
USERS_FILE = os.path.join(DATA_DIR, "users.json")

router = APIRouter()

@router.post("/register")
def register(username: str = Form(...)):
    with open(USERS_FILE, "r+") as f:
        users = json.load(f)
        if username in users:
            return JSONResponse({"message": "User already exists"}, status_code=400)
        users[username] = {}
        f.seek(0)
        json.dump(users, f)
        f.truncate()
    return {"message": "Registered successfully", "username": username}