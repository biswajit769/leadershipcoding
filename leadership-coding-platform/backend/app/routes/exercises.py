import os
from fastapi import APIRouter, Form
from fastapi.responses import JSONResponse

DATA_DIR = "data"
PROGRESS_DIR = os.path.join(DATA_DIR, "progress")

router = APIRouter()

@router.post("/submit_code")
def submit_code(username: str = Form(...), code: str = Form(...), report_filename: str = Form(...)):
    user_dir = os.path.join(PROGRESS_DIR, username)
    report_path = os.path.join(user_dir, report_filename)
    if not os.path.exists(report_path):
        return JSONResponse({"message": "Report not found"}, status_code=404)
    with open(report_path) as f:
        report_data = f.read()
    local_vars = {"report_data": report_data}
    try:
        exec(code, {}, local_vars)
        output = local_vars.get("output", "No output variable set.")
    except Exception as e:
        output = f"Error: {str(e)}"
    return {"output": output}