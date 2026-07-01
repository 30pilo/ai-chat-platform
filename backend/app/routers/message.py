from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.message import (MessageCreate, MessageResponse)
from app.crud.message import (create_message, get_messages)

from app.services.ai import generate_ai_response
from app.utils.dependencies import get_current_user
from fastapi import HTTPException
from app.models.chat import Chat


router = APIRouter(
    prefix="/chats/{chat_id}/messages",
    tags=["Messages"]
)


@router.post("")
def add_message(
        chat_id: int,
        data: MessageCreate,
        db: Session = Depends(get_db),
        current_user=Depends(get_current_user)
):

    chat = db.query(Chat).filter(
        Chat.id == chat_id,
        Chat.user_id == current_user.id
    ).first()

    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")

    # Save user message
    user_message = create_message(
        db=db,
        chat_id=chat_id,
        role="user",
        content=data.content
    )

    messages = get_messages(db, chat_id)

    #Convert to AI format
    ai_messages = [
        {
            "role": m.role if m.role in ["user", "assistant", "system"] else "user",
            "content": m.content
        }
        for m in messages[-10:]
    ]

    ai_messages.insert(0, {
        "role": "system",
        "content": "You are a helpful assistant."
    })

    # Generate AI response using the whole conversation
    ai_text = generate_ai_response(ai_messages, user_id=current_user.id)

    # Save AI response
    ai_message = create_message(
        db=db,
        chat_id=chat_id,
        role="assistant",
        content=ai_text
    )

    return {
        "user_message": {
            "id": user_message.id,
            "content": user_message.content,
            "role": user_message.role,
            "chat_id": user_message.chat_id
        },
        "assistant_message": {
            "id": ai_message.id,
            "content": ai_message.content,
            "role": ai_message.role,
            "chat_id": ai_message.chat_id
        }
    }

@router.get("", response_model=list[MessageResponse])
def read_messages(
        chat_id: int,
        db: Session = Depends(get_db)
):
    return get_messages(db, chat_id)