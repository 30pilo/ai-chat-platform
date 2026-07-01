from pydantic import BaseModel, ConfigDict

class ChatCreate(BaseModel):
    title: str

class ChatResponse(BaseModel):
    id: int
    title: str
    user_id: int

    model_config = ConfigDict(from_attributes=True)