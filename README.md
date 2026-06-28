cat > /mnt/user-data/outputs/library_README.md << 'EOF'
# Library Management API

A REST API for managing a library system — built with FastAPI, SQLAlchemy, and PostgreSQL.

## Live URL

Coming soon — deploying on Render.

---

## What It Does

A fully role-based library management system where admins and members each get access to only what they need.

**Admin**
- Add and manage books in the library catalogue
- Add physical copies of books
- View all loans across the system
- View overdue loans
- Manage user accounts

**Member**
- Browse and search the book catalogue by title, author, or category
- View available copies of any book
- Borrow an available copy
- Return a borrowed copy
- View their own loan history

---

## Features

- JWT authentication — login returns a token, token protects every route
- Role-based access control — admins and members have separate permissions
- Book catalogue — full CRUD for books with title, author, synopsis, and category
- Copy tracking — individual physical copies tracked separately from book records
- Loan system — borrow and return flow with automatic availability updates
- Overdue tracking — admin endpoint showing all unreturned past-due loans
- 14-day loan period — calculated automatically on borrow, stored as due date
- Scalable skeleton architecture — each feature in its own router file

---

## Tech Stack

- **Python** — core language
- **FastAPI** — web framework and automatic API docs
- **SQLAlchemy** — ORM for database access
- **PostgreSQL** — database
- **JWT (python-jose)** — authentication tokens
- **bcrypt (passlib)** — password hashing
- **Render** — deployment
- **Supabase** — hosted PostgreSQL database

---

## Running Locally

**1. Clone the repository**

```
git clone https://github.com/Gabriel9289/library-api.git
cd library-api
```

**2. Create a virtual environment and install dependencies**

```
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Mac/Linux

pip install -r requirements.txt
```

**3. Create a `.env` file in the project root**

```
DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/library
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
BASE_URL=http://127.0.0.1:8000
DEBUG=true
```

**4. Create the database in psql**

```sql
CREATE DATABASE library;
```

**5. Start the server**

```
uvicorn main:app --reload
```

**6. Open the docs**

```
http://localhost:8000/docs
```

---

## API Overview

| Method | Endpoint | Role | Description |
|--------|----------|------|-------------|
| POST | /auth/register | Public | Register a new user |
| POST | /auth/login | Public | Login and receive a JWT token |
| GET | /auth/me | Authenticated | Get current user info |
| GET | / | Public | Health check |
| POST | /books/ | Admin | Add a new book |
| GET | /books/ | Public | List all books |
| GET | /books/search | Public | Search books by title, author, or category |
| GET | /books/{book_id} | Public | Get one book with its copies |
| POST | /copies/ | Admin | Add a copy of a book |
| GET | /copies/{book_id} | Public | List all copies of a book |
| POST | /loans/borrow | Member | Borrow an available copy |
| PATCH | /loans/return/{loan_id} | Member | Return a borrowed copy |
| GET | /loans/my-loans | Member | View own loan history |
| GET | /loans/overdue | Admin | View all overdue loans |

---

## Project Structure

```
library_api/
├── main.py          — router registry and app setup
├── config.py        — environment variables
├── database.py      — SQLAlchemy engine, session, Base
├── models.py        — Book, Copy, User, Loan table definitions
├── auth.py          — JWT auth, password hashing, user verification
├── books.py         — book catalogue routes
├── copies.py        — copy management routes
├── loans.py         — borrow and return routes
├── create_tables.py — interactive table management tool
├── requirements.txt — Python dependencies
└── Procfile         — Render startup command
```

---

## Architecture

This project uses a scalable skeleton pattern. Adding a new feature means:

1. Create a new feature file with an `APIRouter`
2. Add two lines to `main.py`

`main.py`, `database.py`, and `config.py` never change after initial setup.

---

## Author

Gabriel — [github.com/Gabriel9289](https://github.com/Gabriel9289)

Backend developer focused on Python, FastAPI, PostgreSQL, and systems that actually work.
EOF