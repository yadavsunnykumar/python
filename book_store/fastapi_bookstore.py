from fastapi import FastAPI, HTTPException
from data import Book, db
from typing import List

#Initializing the FastAPI app
app = FastAPI()

#Defining the API endpoints
#Get all books
@app.get("/books", response_model=List[Book])
def read_books():
    return db

#Get a single book by ID
@app.get("/books/{book_id}", response_model=Book)
def read_book(book_id: int):
    for book in db:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

#Create a new book
@app.post("/books", response_model=Book, status_code=201)
def create_book(book: Book):
    if any(b.id == book.id for b in db):
        raise HTTPException(status_code=400, detail="Book with this ID already exists")
    db.append(book)
    return book

#Update an existing book
@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, updated_book: Book):
    for idx, book in enumerate(db):
        if book.id == book_id:
            db[idx] = updated_book
            return updated_book
    raise HTTPException(status_code=404, detail="Book not found")

#Delete a book by ID
@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int):
    for idx, book in enumerate(db):
        if book.id == book_id:
            db.pop(idx)
            return
    raise HTTPException(status_code=401, detail="Book not found")
