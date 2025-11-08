from pydantic import BaseModel

class AccountCreate(BaseModel):
    user_id: int

class AccountResponse(BaseModel):
    id: int
    user_id: int
    balance: float

    class Config:
        orm_mode = True
