from pydantic import BaseModel, Field
from typing import List

class Todo(BaseModel):
    id:int =  Field(..., example=1)
    title:str = Field(..., example="Buy groceries")
    content:str =  Field(..., example="I have to buy apple, rice, milk...")
    is_completed:bool = Field(..., example=False)

db:List[Todo] = [
    Todo(id=1, title="Buy groceries", content="I have to buy apple, rice, milk...", is_completed=False),
    Todo(id=2, title="Go to gym", content="I have to go to gym", is_completed=False),
    Todo(id=3, title="Read a book", content="I have to read a book", is_completed=False),
    Todo(id=4, title="Watch a movie", content="I have to watch a movie", is_completed=False),
    Todo(id=5, title="netflix series", content="I have to watch a movie", is_completed=False),
]


