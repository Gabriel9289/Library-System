from fastapi import APIRouter ,Depends,HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List 

from database import get_db
from models import Copy,Book
from auth import get_admin_user,get_current_user

router = APIRouter(prefix="/copies", tags=["Copies"])

class CopyCreate(BaseModel):
    book_id: int

class CopyResponse(BaseModel):
    id:int
    book_id:int
    is_available:bool

    class Config: from_attributes =True


@router.post("/",status_code=201)
def create_copy(data: CopyCreate,db:Session = Depends(get_db),admin: object = Depends(get_admin_user)):
    book = db.query(Book).filter(Book.id == data.book_id).first()
    if not book:
        raise HTTPException(status_code=404,detail="Book not found")
    new_copy = Copy(book_id=data.book_id,is_available=True)


    db.add(new_copy)
    db.commit()
    db.refresh(new_copy)
    return {
    "id": new_copy.id,
    "book_id": new_copy.book_id,
    "title": new_copy.book.title,
    "author": new_copy.book.author,
    "is_available": new_copy.is_available
}

@router.get("/{book_id}",response_model=List[CopyResponse])
def get_copies_for_book(book_id:int,db:Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    copies = db.query(Copy).filter(Copy.book_id == book_id).all()
    return copies