from pydantic import BaseModel, ConfigDict

class MessageCreate(BaseModel):
    content: str

class MessageResponse(BaseModel):
    id: int
    content: str
    role: str
    chat_id: int

    model_config = ConfigDict(from_attributes=True)