print(">>> LOADED api.py FROM BACKEND <<<")
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

FLAG = "purushCtf{0523OSPF}"

class Flag(BaseModel):
    flag: str

@app.post("/submit")
def submit_flag(data: Flag):
    if data.flag == FLAG:
        return {"message": "Correct flag!"}
    return {"message": "womp womp"}