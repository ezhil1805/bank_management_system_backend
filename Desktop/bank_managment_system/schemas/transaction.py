from pydantic import BaseModel

class TransactionCreate(BaseModel):
    account_id: int
    type: str
    amount: float

class TransactionResponse(BaseModel):
    id: int
    account_id: int
    type: str
    amount: float

    class Config:
        orm_mode = True
