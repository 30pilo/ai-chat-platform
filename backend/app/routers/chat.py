from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.chat import ChatCreate, ChatResponse
from app.crud.chat import create_chat, get_chats
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/chats", tags=["Chats"])

@router.post("", response_model=ChatResponse)
def create_new_chat(
    chat: ChatCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return create_chat(
        db,
        chat.title,
        int(current_user)
    )

@router.get("", response_model=list[ChatResponse])
def read_chats(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_chats(db, int(current_user))

