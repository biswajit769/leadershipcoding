import os
import json
from fastapi import APIRouter

DATA_DIR = "data"
MODULES_DIR = os.path.join(DATA_DIR, "modules")

router = APIRouter()

@router.get("/modules")
def list_modules():
    modules = []
    for fname in os.listdir(MODULES_DIR):
        if fname.endswith(".json"):
            with open(os.path.join(MODULES_DIR, fname)) as f:
                modules.append(json.load(f))
    return modules