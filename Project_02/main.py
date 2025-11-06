from fastapi import FastAPI,Path,Query,HTTPException
from pydantic import BaseModel,Field
from starlette import status

app = FastAPI()


class Book(BaseModel):
    id: int 
    title: str = Field(min_length=3)
    author: str = Field(min_length=3)
    description: str = Field(min_length=5, max_length=100)
    rating: float = Field(ge=0, le=5)
    publish_date: int



BOOKS = [
    Book(id=1, title="The Great Gatsby", author="F. Scott Fitzgerald", description="A novel set in the Roaring Twenties.", rating=4.5, publish_date=1925),
    Book(id=2, title="To Kill a Mockingbird", author="Harper Lee", description="A novel about racial injustice in the Deep South.", rating=4.8, publish_date=1960),
    Book(id=3, title="1984", author="George Orwell", description="A dystopian novel about totalitarianism.", rating=4.7, publish_date=1949),
    Book(id=4, title="Pride and Prejudice", author="Jane Austen", description="A classic romance novel.", rating=4.6, publish_date=1813),
    Book(id=5, title="The Catcher in the Rye", author="J.D. Salinger", description="A novel about teenage rebellion and angst.", rating=4.3, publish_date=1951),
    Book(id=6, title="The Hobbit", author="J.R.R. Tolkien", description="A fantasy novel about a hobbit's adventure.", rating=4.9, publish_date=1937)
]


@app.get("/books", status_code=status.HTTP_200_OK)
def get_all_books():
    return BOOKS


@app.get("/books/rating/", status_code=status.HTTP_200_OK)
def get_book_by_rating(book_rating: float):
    books_to_return = [book for book in BOOKS if book.rating == book_rating]
    return books_to_return


@app.get("/books/publis", status_code=status.HTTP_200_OK)
def read_book_by_publish_date(publish_date: int=Query(gt=1888,lt=2025)):
    books_to_return = [book for book in BOOKS if book.publish_date == publish_date]
    return books_to_return


@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)   # keep this LAST
def get_book_by_id(book_id: int=Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


@app.post("/create_book", status_code=status.HTTP_201_CREATED)
def create_book(book: Book):
    new_book = Book(**book.model_dump()) #To transform into book dictionary to object
    BOOKS.append(find_id(new_book))
    return {"message": "Book created successfully", "book": book}


def find_id(book=Book):
    book.id=1 if len(BOOKS) == 0 else BOOKS[-1].id+1
    return book


@app.put("/books/update_book", status_code=status.HTTP_200_OK)
def update_book(updated_book:Book):   
    book_found=False
    for i in range(len(BOOKS)):
        if BOOKS[i].id==updated_book.id:
             BOOKS[i]=updated_book
             book_found=True
    if not book_found:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book updated successfully", "book": updated_book}


@app.delete("/books/{book_id}", status_code=status.HTTP_200_OK)
def delete_book(book_id:int=Path(gt=0)):
   book_found=False
   for i in range(len(BOOKS)):
        if BOOKS[i].id==book_id:
             BOOKS.pop(i)
             book_found=True
   if not book_found:
       raise HTTPException(status_code=404, detail="Book not found")
   return {"message": "Book deleted successfully"}
