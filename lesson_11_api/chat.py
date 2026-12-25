from fastapi import APIRouter
from pydantic import BaseModel, Field


router = APIRouter(prefix="/chat", tags=["聊天"])


class ChatInput(BaseModel):
    content: str = Field(min_length=1, max_length=500)


@router.post("/messages")
def create_chat_message(data: ChatInput) -> dict:
    return {
        "role": "assistant",
        "content": f"已收到：{data.content}",
    }
