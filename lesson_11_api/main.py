from fastapi import FastAPI

from lesson_11_api.chat import router as chat_router
from lesson_11_api.users import router as users_router


app = FastAPI(title="路由拆分学习示例")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(chat_router)
app.include_router(users_router)
