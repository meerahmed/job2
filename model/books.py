from database import Base
from sqlalchemy import Column,Integer,String


class Book(Base):
    __tablename__ = "books"
    book_id  = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(120))
    author = Column(String(120))
    status = Column(String(50))

