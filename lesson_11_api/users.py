from fastapi import APIRouter


router = APIRouter(prefix="/users", tags=["用户"])


@router.get("/{user_id}")
def get_user(user_id: int) -> dict:
    return {
        "user_id": user_id,
        "name": "小明",
    }
