from fastapi import FastAPI
from app.db.database import Base, engine
from app.models.user import User
from app.routers.user import router as user_router
from app.routers import auth, chat
from app.models.message import Message
from app.routers.message import router as message_router

app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "API + DB connected"}

app.include_router(user_router)
app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(message_router)