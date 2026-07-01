from sqlalchemy.orm import Session

from app.models.user import User
from app.utils.security import verify_password


def authenticate_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()

    print("User found:", user)

    if not user:
        print("No user found")
        return None

    print("Stored hash:", user.hashed_password)

    is_valid = verify_password(password, user.hashed_password)

    print("Password valid:", is_valid)

    if not is_valid:
        return None

    return user