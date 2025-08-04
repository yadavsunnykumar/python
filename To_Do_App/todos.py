from fastapi import FastAPI,HTTPException
from data import db, Todo
from typing import List

app = FastAPI()

#Defining the API endpoints
# To get all the todos
@app.get("/todos", response_model=List[Todo])
def get_all_todos():
    return db

# To get a single todo by ID
@app.get("/todos/{id}", response_model = Todo)
def get_todo_by_id(id: int):
    for todo in db:
        if todo.id == id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


#To create new Todos
@app.post("/todos", response_model = Todo)
def create_todo(todo:Todo):
    if any(td.id == todo.id for td in db):
        raise HTTPException(status_code=400, detail="This todo id already exists")
    db.append(todo)
    return todo

#update the specific todo
@app.put("/todos/{id}", response_model=Todo)
def update_todo(id:int,updated_todo:Todo):
    for idx, todo in enumerate(db):
        if id == todo.id:
            db[idx] = updated_todo
            return updated_todo
    raise HTTPException(status_code=400, detail="Given id not found for updation")


#delete the specific todo
@app.delete('/todos/{id}', status_code=204)
def delete_todo(id:int):
    for idx, todo in enumerate(db):
        if id == todo.id:
            db.pop(idx)
            return
    raise HTTPException(status_code = 401, detail="Details not found")