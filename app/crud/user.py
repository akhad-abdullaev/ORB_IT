from sqlalchemy.orm import Session
from app.schemas.user import UserCreate
from app.models.user import User
from passlib.context import CryptContext
import random


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")



def get_user(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


def create_user(db: Session, user: UserCreate):
    hashed_password = pwd_context.hash(user.password)
    verification_code = generate_verification_code()
    db_user = User(
        email=user.email,
        full_name=user.full_name,
        hashed_password=hashed_password,
        role=user.role,
        is_active=True,
        is_verified=False,
        verification_code=verification_code
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


def authenticate_user(db: Session, email: str, password: str):
    user = get_user(db, email)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user


def generate_verification_code():
    return str(random.randint(100000, 999999))


def set_verification_code(db: Session, user: User):
    code = generate_verification_code()
    user.verification_code = code
    db.commit()
    db.refresh(user)
    return code
