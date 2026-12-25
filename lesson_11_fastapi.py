"""第 11 课：FastAPI 第一个接口。"""

import time

from fastapi import Depends, FastAPI, HTTPException, Query, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

app = FastAPI(title="学习用 AI 接口")


@app.middleware("http")
async def request_logger(request: Request, call_next):
    start = time.perf_counter()
    try:
        response = await call_next(request)
    except Exception:
        elapsed = time.perf_counter() - start
        print(f"{request.method} {request.url.path} 500 {elapsed:.3f}s")
        raise

    elapsed = time.perf_counter() - start
    print(f"{request.method} {request.url.path} {response.status_code} {elapsed:.3f}s")
    return response


@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError):
    return JSONResponse(
        status_code=400,
        content={
            "error": "invalid_value",
            "detail": str(exc),
            "path": request.url.path,
        },
    )


@app.get("/hello")
def hello() -> dict[str, str]:
    return {"message": "Hello, AI!"}


@app.get("/items/{item_id}")
def get_item(item_id: int, keyword: str | None = None) -> dict:
    return {
        "item_id": item_id,
        "keyword": keyword,
        "message": f"正在查询编号为 {item_id} 的项目",
    }


class MessageInput(BaseModel):
    role: str = Field(min_length=1, max_length=20)
    content: str = Field(min_length=1, max_length=500)


class MessageResult(BaseModel):
    message: str
    data: MessageInput


@app.post("/messages", response_model=MessageResult)
def create_message(data: MessageInput) -> dict:
    return {
        "message": "消息接收成功",
        "data": data.model_dump(),
        "debug_token": "这个字段不会返回给客户端",
    }


class UserProfile(BaseModel):
    user_id: int
    name: str
    email: str


@app.get("/profile", response_model=UserProfile)
def get_profile() -> dict:
    return {
        "user_id": 1,
        "name": "小明",
        "email": "xiaoming@example.com",
        "password": "不会返回",
    }


@app.get("/search")
def search(keyword: str = Query(min_length=2, max_length=50)) -> dict:
    if keyword.lower() == "missing":
        raise HTTPException(status_code=404, detail="没有找到相关内容")

    return {"keyword": keyword, "results": [f"与 {keyword} 相关的结果"]}


def pagination(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
) -> dict[str, int]:
    return {"page": page, "limit": limit}


@app.get("/reports")
def get_reports(paging: dict[str, int] = Depends(pagination)) -> dict:
    return {
        "message": "报告列表",
        "page": paging["page"],
        "limit": paging["limit"],
    }


@app.get("/calculate")
def calculate(number: int) -> dict[str, int]:
    if number < 0:
        raise ValueError("number 必须大于等于 0")
    return {"number": number, "double": number * 2}
