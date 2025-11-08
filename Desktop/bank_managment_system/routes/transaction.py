from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models.transaction import Transaction
from models.account import Account
from schemas.transaction import TransactionCreate, TransactionResponse

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=TransactionResponse)
def make_transaction(tx: TransactionCreate, db: Session = Depends(get_db)):
    account = db.query(Account).filter(Account.id == tx.account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    if tx.type == "deposit":
        account.balance += tx.amount
    elif tx.type == "withdraw":
        if account.balance < tx.amount:
            raise HTTPException(status_code=400, detail="Insufficient funds")
        account.balance -= tx.amount
    else:
        raise HTTPException(status_code=400, detail="Invalid transaction type")

    transaction = Transaction(account_id=account.id, type=tx.type, amount=tx.amount)
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction
