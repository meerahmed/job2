from pydantic import BaseModel, ConfigDict
from typing import Optional, List

class BooksCreate(BaseModel):
    title:str
    author: str
    status: str


class BooksResponse(BooksCreate):
    book_id: int
    model_config = ConfigDict(from_attributes=True)

# List response
class BooksListResponse(BaseModel):
    data: List[BooksResponse]
    total: int


class BooksUpdate(BaseModel):
    title : Optional[str] = None
    author: Optional[str] = None
    status: Optional[str] = None
   

class BooksUpdateResponse(BaseModel):
    message: str
    data: BooksResponse | None = None
    status_code: int

class BookBorrowResponse(BaseModel):
    message:str
    data: BooksResponse | None = None
    status_code : int

# Delete response
class BooksDeleteResponse(BaseModel):
    message: str
    data: Optional[BooksResponse] = None,
    status_code: int
    

    


