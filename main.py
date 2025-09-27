from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="sabuha", version="0.1.0")

@app.get("/health")
async def health():
    return {"status": "ok"}

class EchoIn(BaseModel):
    message: str

@app.post("/echo")
async def echo(payload: EchoIn):
    return {"echo": payload.message}
