from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from fastapi import FastAPI, Depends, HTTPException
from typing import List
from model import Customer, engine
from schemas import CustomerOut



SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
app = FastAPI()

def get_db():
    try:
        db = SessionLocal()
        yield db

    finally:
        db.close()

@app.get("/customers", response_model=List[CustomerOut])
def get_customers(db: Session = Depends(get_db)):

    return db.query(Customer).all()

@app.get("/customer/{customer_id}", response_model=CustomerOut)
def get_customer_with_id(customer_id: int, db: Session = Depends(get_db)):

    customer = db.query(Customer).filter(Customer.id == customer_id).first()

    if customer is None:
        raise HTTPException(status_code = 404, detail = "Customer not found ")

    return customer
