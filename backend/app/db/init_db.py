from app.db.database import Base, engine
from app.models.user import User
from app.models.chat import Chat
from app.models.message import Message

print("IMPORT OK:", User, Chat, Message)

def init_db():
    print("CREATE TABLES START")
    Base.metadata.create_all(bind=engine)