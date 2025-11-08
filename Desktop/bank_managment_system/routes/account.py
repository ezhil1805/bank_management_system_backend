from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models.account import Account
from schemas.account import AccountCreate, AccountResponse

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=AccountResponse)
def create_account(account: AccountCreate, db: Session = Depends(get_db)):
    new_account = Account(user_id=account.user_id, balance=0.0)
    db.add(new_account)
    db.commit()
    db.refresh(new_account)
    return new_account
