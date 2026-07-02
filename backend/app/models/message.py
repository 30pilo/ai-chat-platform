from sqlalchemy import Column, Integer, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.db.database import Base
from sqlalchemy import Column, Integer, Text, ForeignKey, String


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)

    content = Column(Text, nullable=False)
    role = Column(Text, nullable=False)  # "user" or "assistant"

    chat_id = Column(Integer, ForeignKey("chats.id"))

    chat = relationship("Chat", back_populates="messages")
