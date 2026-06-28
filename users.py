from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import User
from auth import get_current_user, get_admin_user, serialize_user

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/")
def list_users(db: Session = Depends(get_db)):
    users = db.query(User).filter(User.is_active == True).all()
    return [serialize_user(u) for u in users]


@router.get("/{username}")
def get_user(
    username:     str,
    db:           Session = Depends(get_db),
    current_user: User    = Depends(get_current_user)
):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return serialize_user(user)


@router.delete("/{username}", status_code=204)
def delete_user(
    username:   str,
    db:         Session = Depends(get_db),
    admin_user: User    = Depends(get_admin_user)
):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()