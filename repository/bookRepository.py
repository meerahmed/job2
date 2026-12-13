from database import sessionLocal
from model.books import Book
from schema import BooksCreate,BooksUpdate,BooksResponse
from fastapi import status

class BookRepository:
    def __init__(self):
        self.connection = sessionLocal()


    def add_book(self, book: Book):
        self.connection.add(book)
        self.connection.commit()
        self.connection.refresh(book)
        return book
    
    def update_book(self, bookId: str, data: dict):
        existBook = self.connection.query(Book).filter(Book.book_id == bookId).first()
        if existBook:
            for key, value in data.items():
                setattr(existBook, key,value)
            self.connection.commit()
            self.connection.flush()
            self.connection.refresh(existBook)
            # return existBook
            return {
                "message": "Books Update Successfully",
                "data": existBook,
                "status": status.HTTP_200_OK
                }
        else:
             return {
                    "message": "Books is not found",
                    "data": existBook,
                    "status": status.HTTP_404_NOT_FOUND
                }

    def update_book_borrow(self, borrow_book: BooksUpdate):
            self.connection.merge(borrow_book)
            self.connection.commit()
            self.connection.refresh(borrow_book)
            return {
                    "message": "Books Borrow Successfully",
                    "data": borrow_book,
                    "status": status.HTTP_200_OK
                    }
    def update_book_return(self, return_book: BooksUpdate):
                self.connection.merge(return_book)
                self.connection.commit()
                self.connection.refresh(return_book)
                return {
                        "message": "Books Return Successfully",
                        "data": return_book,
                        "status": status.HTTP_200_OK
                        }
        
    def all_books(self):
        bookList = self.connection.query(Book).all()
        return bookList

    def book_with_book_id(self, bookId):
        existsBook = self.connection.query(Book).filter(Book.book_id == bookId).first()
        print(existsBook)
        if existsBook:
            return existsBook
        
    def book_with_book_id_op(self, bookId, operation):
            if operation == "borrow":
                existsBook = self.connection.query(Book).filter(Book.book_id == bookId, Book.status == "available").first()
            elif operation == "return":
                existsBook = self.connection.query(Book).filter(Book.book_id == bookId, Book.status == "Borrowed").first()
            if existsBook:
                return existsBook
            else:
                 return None
    def book_delete(self, bookId):
        existBook = self.connection.query(Book).filter(Book.book_id == bookId).first()
        if existBook is None:
            return {"message": "Books is not found",
                    "data": existBook,
                    "status": status.HTTP_404_NOT_FOUND
                    }
        self.connection.delete(existBook)
        self.connection.commit()

        return  {"message": "Book is delete Successfully","data":existBook, "status": 200}


  
