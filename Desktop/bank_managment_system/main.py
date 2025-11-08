from fastapi import FastAPI
from database import Base, engine
from models import user, account, transaction
from routes import auth, account, transaction

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Banking System API")

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(account.router, prefix="/accounts", tags=["Accounts"])
app.include_router(transaction.router, prefix="/transactions", tags=["Transactions"])
