from fastapi import APIRouter, status, HTTPException
from services.bookService import BooksService
from schema import BooksCreate, BooksResponse,BooksListResponse, BooksUpdate,BooksDeleteResponse,BooksUpdateResponse,BookBorrowResponse


router = APIRouter(prefix = "/Library", tags=["Library"])

# List All Book
@router.get("/book-list", response_model=BooksListResponse, status_code=status.HTTP_200_OK)
def get_all_book():
    service = BooksService()
    try:
        allBooks = service.all_books()
        if len(allBooks)>0:
            return {
                    "data": allBooks,
                    "total": len(allBooks)
                    }
        else:
            return {
                "data": "Book List is Empty",
                "total": len(allBooks)
            }       
    except:
        raise ValueError("Data not found")

#  Create New Book 
   
@router.post("/book-create", response_model=BooksResponse,  status_code=status.HTTP_201_CREATED)
def add_book(book_create:BooksCreate):
    service = BooksService()
    try:
        newBook = service.add_books(book_create)
        return newBook
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(e)
        )
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Internal Servre Error"
        )


# Borrow a book 
@router.patch("/borrow-book/{bookId}", response_model=BookBorrowResponse)
def borrow_book(bookId):
    service = BooksService()
    try:
        borrowBook = service.borrow_Book(bookId)
        return {
            "message": borrowBook.get("message"),
            "data" : borrowBook.get("data"),
            "status_code": borrowBook.get("status")
        }
    except Exception as e:
        raise HTTPException(
            detail=str(e),
            status_code=status.HTTP_404_NOT_FOUND
        )

    
# Return a book 
@router.patch("/return-book/{bookId}", response_model=BookBorrowResponse)
def return_book(bookId):
    service = BooksService()
    try:
        returnBook = service.return_Book(bookId)
        return {
            "message": returnBook.get("message"),
            "data" : returnBook.get("data"),
            "status_code": returnBook.get("status")
        }
    except Exception as e:
        raise HTTPException(
            detail=str(e),
            status_code=status.HTTP_404_NOT_FOUND
        )

# Update the book

@router.patch("/book-update/{bookId}", response_model=BooksUpdateResponse)
def update_book(bookId, update_book:BooksUpdate):
    service = BooksService()
    try:
        updateBook = service.update_book(bookId, update_book)
        
        return {
            "message": updateBook.get("message"),
            "data": updateBook.get("data"),
            "status_code":  updateBook.get("status") 
            }
    except Exception as e:
        raise HTTPException(
            detail=str(e),
            status_code=status.HTTP_404_NOT_FOUND
        )


# Delete a Book with Book id
    
@router.delete("/book-delete/{bookId}", response_model=BooksDeleteResponse, status_code=status.HTTP_200_OK)
def delete_book(bookId):
    service = BooksService()
    try:
        removeBook = service.delete_book(bookId)
        
        return {
            "message": removeBook.get('message'),
            "data": removeBook.get('data'),
            "status_code": removeBook.get('status')
            }
       
    except Exception as e:
        raise HTTPException(
            detail=str(e),
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT
        )