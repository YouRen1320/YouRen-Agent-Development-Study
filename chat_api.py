from fastapi import FastAPI
from pydantic import BaseModel, Field


app = FastAPI()


class ChatInput(BaseModel):
    message: str = Field(min_length=1, max_length=1000)


@app.post("/chat")
def chat(data: ChatInput) -> dict[str, str]:
    return {"reply": f"你刚才说的是：{data.message}"}
