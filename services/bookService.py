from repository.bookRepository import BookRepository
from model.books import Book
from schema import BooksCreate, BooksUpdate, BooksResponse,BooksListResponse,BooksDeleteResponse
class BooksService():
    def __init__(self):
        self.connection = BookRepository()


    def add_books(self, books_create: BooksCreate):
        # exitsBook = self.connection.book_with_book_name(books_create.name)
        # if exitsBook:
        #     raise ValueError("Book with Book ID is already Exits")

        model = Book(**books_create.model_dump())
        newBook = self.connection.add_book(model)
        return newBook
    
    def all_books(self):
        allBookList = self.connection.all_books()
        return allBookList

    def delete_book(self, bookId):
        result =  self.connection.book_delete(bookId)
        return result
    
    def update_book(self, bookId, update_book:BooksUpdate):
        data = update_book.model_dump(exclude_unset=True, exclude_none=True)
        result =  self.connection.update_book(bookId, data)
        return result

    def borrow_Book(self, bookId):
        existBook = self.connection.book_with_book_id_op(bookId, "borrow")
        if existBook is None:
            return {
                    "message": "Books is not Available Please Wait Until is Returned",
                    "data": existBook,
                    "status": 200
                    }
        existBook.status = 'Borrowed'
        result = self.connection.update_book_borrow(existBook)
        return result
    
    def return_Book(self, bookId):
        existBook = self.connection.book_with_book_id_op(bookId, "return")
        if existBook is None:
            return {
                    "message": "Books is not Borrowed yet its already Available",
                    "data": existBook,
                    "status": 200
                    }
        existBook.status = 'available'
        result = self.connection.update_book_return(existBook)
        return result

    
 




        

