from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from backend.api.calendly_integration import router as calendly_router
import os, sys
from pathlib import Path

# Ensure path correctness when running from repo root
BASE_DIR = Path(__file__).resolve().parents[0]
sys.path.append(str(BASE_DIR))

app = FastAPI(title="Mock Calendly Scheduling API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(calendly_router)

@app.get("/")
def root():
    return {"message": "Mock Calendly Scheduling API. Use /api/calendly/availability and /api/calendly/book"}

if __name__ == "__main__":
    # Start uvicorn programmatically so you can run `python backend/main.py`
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=False)
