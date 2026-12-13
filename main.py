from fastapi import FastAPI
from database import Base,engine
from router.books_controller import router
from model import books

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Book Tracker")
app.include_router(router)  

@router.get("/")
def home():
    return {"message": "Library Book Tracker API is running"}