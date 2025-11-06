from typing import Union
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# ---------------------------------------------------------------------
# Item Model and Routes (from FastAPI tutorial)
# ---------------------------------------------------------------------
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}


@app.post("/items/")
async def create_item(item: Item):
    item_dict = item.dict()
    if item.tax is not None:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})
    return item_dict


# ---------------------------------------------------------------------
# Book API
# ---------------------------------------------------------------------

# Define a Pydantic model for Book
class Book(BaseModel):
    id: int
    title: str
    author: str


# In-memory data
BOOKS = [
    {"id": 1, "title": "1984", "author": "George Orwell"},
    {"id": 2, "title": "To Kill a Mockingbird", "author": "Harper Lee"},
    {"id": 3, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald"},
    {"id": 4, "title": "Moby Dick", "author": "Herman Melville"},
    {"id": 5, "title": "Pride and Prejudice", "author": "Jane Austen"},
]

class Book(BaseModel):
    id: int
    title: str
    author: str


# Get all books
@app.get("/books")
def get_books():
    return BOOKS


# Get a specific book by ID
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in BOOKS:
        if book["id"] == book_id:
            return book
    return {"error": "Book not found"}


# Filter books using query parameters (author or title)
@app.get("/getbooks/")
def filter_books(author: str | None = None, title: str | None = None):
    books_to_return = []
    for book in BOOKS:
        if author and book.get("author").casefold() == author.casefold():
            books_to_return.append(book)
        elif title and book.get("title").casefold() == title.casefold():
            books_to_return.append(book)
    return books_to_return


# Create a new book
@app.post("/books/create")
def create_book(new_book: Book):
    BOOKS.append(new_book)
    return BOOKS


# Update an existing book
@app.put("/books/update")
def update_book(updated_book: Book):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("id") == updated_book.id:
            BOOKS[i] = updated_book
            return BOOKS[i]
    return {"error": "Book not found"}


# Delete a book by ID
@app.delete("/books/delete/{book_id}")
def delete_book(book_id: int):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("id") == book_id:
            deleted_book = BOOKS.pop(i)
            return deleted_book
    return {"error": "Book not found"}
