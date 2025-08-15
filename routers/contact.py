# routers/contact.py
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from database import SessionLocal
from schemas import ContactCreate, ContactOut
import crud

router = APIRouter(prefix="/contacts", tags=["contacts"])
security = HTTPBearer()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    token = credentials.credentials
    user = crud.get_user_by_token(db, token)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")
    return user

@router.post("/", response_model=ContactOut)
def create_contact(contact: ContactCreate, user=Depends(get_current_user), db: Session = Depends(get_db)):
    return crud.create_contact(db, user.id, contact.name, contact.phone, contact.email)

@router.get("/", response_model=list[ContactOut])
def list_all(q: str = None, user=Depends(get_current_user), db: Session = Depends(get_db)):
    return crud.list_contacts(db, user.id, q)

@router.delete("/{contact_id}")
def remove_contact(contact_id: int, user=Depends(get_current_user), db: Session = Depends(get_db)):
    ok = crud.delete_contact(db, user.id, contact_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Not found")
    return {"detail": "deleted"}
