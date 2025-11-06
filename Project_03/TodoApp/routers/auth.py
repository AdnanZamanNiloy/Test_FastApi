from typing import Annotated
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import SessionLocal
from models import User
from passlib.context import CryptContext
from fastapi import status
from fastapi.security import OAuth2PasswordRequestForm




router = APIRouter()

# Password hashing context
bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class CreateUser(BaseModel):
    username: str
    email: str
    first_name: str
    last_name: str
    password: str
    role: str


# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db # Provide a database session to the caller
    finally:
        db.close()

# Type alias for DB session dependency
db_dependency = Annotated[Session, Depends(get_db)]



def authenticate_user(db: Session, username: str, password: str):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return False
    if not bcrypt_context.verify(password, user.hashed_password):
        return False
    return user



@router.post("/auth", status_code=status.HTTP_201_CREATED)
def create_user(db: db_dependency, user: CreateUser):
    create_user_model = User(
        username=user.username,
        email=user.email,
        first_name=user.first_name,
        last_name=user.last_name,
        hashed_password=bcrypt_context.hash(user.password),
        role=user.role,
        is_active=True
    )

    db.add(create_user_model)
    db.commit()
    db.refresh(create_user_model)

    return create_user_model

@router.post("/token")
def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm , Depends()], db: db_dependency):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:    
        return 'Failed Authentication'
    return 'Successfully Authenticated'