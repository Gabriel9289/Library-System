from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from database import Base, engine
import models  # noqa


#  Always runs on startup 
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library API")

#  Middleware 
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#  Static frontend 
app.mount("/app", StaticFiles(directory="frontend", html=True), name="frontend")

#  Routers 
from auth  import router as auth_router
from books  import router as books_router
from loans import router as loans_router


app.include_router(auth_router)
app.include_router(books_router)
app.include_router(loans_router)



# Health check
@app.get("/")
def root():
    return {"status": "ok", "app": "Library API"}