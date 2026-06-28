from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional

from database import get_db
from models import Book
from auth import get_current_user, get_admin_user

router = APIRouter(prefix="/books", tags=["Book"])

class BookCreate(BaseModel):
    title: str
    author: str
    synopsis: Optional[str]=None
    category: Optional[str]=None

 
@router.get("/")
def book_list(db: Session = Depends(get_db)):
    books = db.query(Book).all()
    return books

@router.get("/search")
def search_book( title: Optional[str]=None,
                     author: Optional[str]=None,
                     category: Optional[str]=None,
                     db:Session = Depends(get_db)):
    query= db.query(Book)
    if category is not None:
        query= query.filter(Book.category.ilike(f"%{category}%"))
    if title is not None:
        query= query.filter(Book.title.ilike(f"%{title}%"))
    if author is not None:
        query= query.filter(Book.author.ilike(f"%{author}%"))
    
    return query.all()

@router.get("/{book_id}")
def get_book(book_id:int,db:Session=Depends(get_db)):
    book = db.query(Book).filter(Book.id==book_id).first()
    if not book:
        raise HTTPException(status_code=404,detail="Book not found")
    
    
    return{
        "id": book.id,
        "title": book.title,
        "author": book.author,
        "synopis": book.synopsis,
        "category": book.category,
        "copies": [{"id":c.id,"is_available":c.available,  } for c in book.copies]
    }

@router.post("/", status_code=201)
def add_book(data: BookCreate,db:Session = Depends(get_db),admin: object = Depends(get_admin_user)):

    book = Book(title=data.title,author=data.author,synopsis=data.synopsis,category=data.category)

    db.add(book)
    db.commit()
    db.refresh(book)
    return {"id": book.id, "title": book.title, "author": book.author}

