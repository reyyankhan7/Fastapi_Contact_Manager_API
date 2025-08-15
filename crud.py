# crud.py
from sqlalchemy.orm import Session
from models import User, Token, Contact
from passlib.context import CryptContext
from uuid import uuid4
from typing import Optional

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, name: str, email: str, password: str):
    hashed = pwd_context.hash(password)
    user = User(name=name, email=email, hashed_password=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def verify_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if not user or not pwd_context.verify(password, user.hashed_password):
        return None
    return user

def create_token(db: Session, user: User):
    t = str(uuid4())
    token = Token(token=t, user_id=user.id)
    db.add(token)
    db.commit()
    db.refresh(token)
    return token

def get_user_by_token(db: Session, token_str: str):
    token = db.query(Token).filter(Token.token == token_str).first()
    if not token:
        return None
    return db.query(User).filter(User.id == token.user_id).first()

def create_contact(db: Session, owner_id: int, name: str, phone: str, email: Optional[str] = None):
    c = Contact(name=name, phone=phone, email=email, owner_id=owner_id)
    db.add(c)
    db.commit()
    db.refresh(c)
    return c

def list_contacts(db: Session, owner_id: int, q: Optional[str] = None):
    query = db.query(Contact).filter(Contact.owner_id == owner_id)
    if q:
        return query.filter(Contact.name.contains(q)).all()
    return query.all()

def delete_contact(db: Session, owner_id: int, contact_id: int):
    c = db.query(Contact).filter(Contact.owner_id == owner_id, Contact.id == contact_id).first()
    if not c:
        return False
    db.delete(c)
    db.commit()
    return True
