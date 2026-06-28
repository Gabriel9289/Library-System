from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

class Book(Base):
    __tablename__ = "books"
    id           = Column(Integer, primary_key=True, index=True)
    title        = Column(String(255), nullable=False, index=True)
    author       = Column(String(255), nullable=False)
    synopsis     = Column(Text, nullable=True)
    category     = Column(String(100), nullable=True)
    created_at   = Column(DateTime(timezone=True), server_default=func.now())
    copies       = relationship("Copy", back_populates="book")

class Copy(Base):
    __tablename__ = "copies"
    id           = Column(Integer, primary_key=True, index=True)
    book_id      = Column(Integer, ForeignKey("books.id"), nullable=False)
    is_available = Column(Boolean, default=True)
    created_at   = Column(DateTime(timezone=True), server_default=func.now())
    book         = relationship("Book", back_populates="copies")
    loans        = relationship("Loan", back_populates="copy")

class User(Base):
    __tablename__ = "users"
    id              = Column(Integer, primary_key=True, index=True)
    username        = Column(String(50), unique=True, nullable=False, index=True)
    email           = Column(String(255), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    display_name    = Column(String(100), nullable=True)
    is_active       = Column(Boolean, default=True)
    is_admin        = Column(Boolean, default=False)
    created_at      = Column(DateTime(timezone=True), server_default=func.now())
    loans           = relationship("Loan", back_populates="user")

class Loan(Base):
    __tablename__ = "loans"
    id          = Column(Integer, primary_key=True, index=True)
    copy_id     = Column(Integer, ForeignKey("copies.id"), nullable=False)
    user_id     = Column(Integer, ForeignKey("users.id"), nullable=False)
    borrowed_at = Column(DateTime(timezone=True), server_default=func.now())
    due_date    = Column(DateTime(timezone=True), nullable=False)
    returned_at = Column(DateTime(timezone=True), nullable=True)
    copy        = relationship("Copy", back_populates="loans")
    user        = relationship("User", back_populates="loans")