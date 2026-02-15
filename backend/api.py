print(">>> LOADED api.py FROM BACKEND <<<")
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve frontend static assets (CSS, JS, txt)
app.mount("/static", StaticFiles(directory="frontend"), name="static")

FLAG = "purushCtf{0523OSPF}"

class Flag(BaseModel):
    flag: str

# ✅ ROOT ROUTE → serves index.html
@app.get("/")
def root():
    return FileResponse("frontend/index.html")

@app.post("/submit")
def submit_flag(data: Flag):
    if data.flag == FLAG:
        return {"message": "Correct flag!"}
    return {"message": "womp womp"}