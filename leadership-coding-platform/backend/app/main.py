from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import users, modules, exercises, progress

app = FastAPI(
    title="Leadership Coding Platform MVP",
    description="API backend for coding skills training platform for leadership.",
    version="0.1.0"
)

# Add this block before including routers
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Or specify ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers from route modules
app.include_router(users.router, prefix="")
app.include_router(modules.router, prefix="")
app.include_router(exercises.router, prefix="")
app.include_router(progress.router, prefix="")

# Optional: Root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to the Leadership Coding Platform MVP API"}