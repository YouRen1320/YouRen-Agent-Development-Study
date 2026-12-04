from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/hello")
def hello():
    return {"message": "Hello, AI!"}

class EchoInput(BaseModel):
    text:str

@app.post("/echo")
def echo(data:EchoInput):
    return {"text":data.text}

class NoteCheckInput(BaseModel):
    requirements:list[str]
    notes:str

class NoeCheckResult(BaseModel):
    missing:list[str]