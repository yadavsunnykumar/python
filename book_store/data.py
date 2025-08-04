from pydantic import BaseModel, Field
from typing import List
from datetime import date
class Book(BaseModel):
    id: int = Field(..., example=1)
    author: str = Field(..., example="George Orwell")
    publish_date: date = Field(..., example="1949-06-08")
    title: str = Field(..., example="1984")

# Example data
db: List[Book] = [
    Book(id=1, author="George Orwell", publish_date=date(1949, 6, 8), title="1984"),
    Book(id=2, author="Harper Lee", publish_date=date(1960, 7, 11), title="To Kill a Mockingbird"),
    Book(id=3, author="J.K. Rowling", publish_date=date(1997, 6, 26), title="Harry Potter and the Philosopher's Stone"),
]