from fastapi import APIRouter,Depends ,HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime,timedelta,timezone

from database import get_db
from models import Loan, Copy, User
from auth import get_admin_user,get_current_user

router= APIRouter(prefix="/loans",tags=["Loans"])

class LoansCreate(BaseModel):
    copy_id: int

LOAN_PERIOD_DAYS = 14


@router.post("/borrow", status_code=201)
def borrow_copy(data: LoansCreate,db: Session = Depends(get_db),current_user:User=Depends(get_current_user)):
    copy = db.query(Copy).filter(Copy.id == data.copy_id).filter()
    if not copy:
        raise HTTPException(status_code=404, detail="Copy not found")
    if not copy.is_available:
        raise HTTPException(status_code=400, detail="this copy is already borrowed")