from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from uuid import uuid4
from datetime import datetime

app = FastAPI()

# -----------------------
# Pydantic Models
# -----------------------

class Todo(BaseModel):
    title: str
    is_completed: bool = False


class TodoResponse(Todo):
    id: str
    created_at: datetime


# Fake Database 
todos = []

# -----------------------
# Create Todo
# -----------------------

@app.post("/create", response_model=TodoResponse)
def create_todo(todo: Todo):
    new_todo = {
        "id": str(uuid4()),
        "title": todo.title,
        "is_completed": todo.is_completed,
        "created_at": datetime.utcnow()
    }

    todos.append(new_todo)
    return new_todo


# -----------------------
# Get All Todos
# -----------------------

@app.get("/", response_model=List[TodoResponse])
def get_todos():
    return todos


# -----------------------
# Update Todo
# -----------------------

@app.put("/update/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: str, updated_todo: Todo):
    for todo in todos:
        if todo["id"] == todo_id:
            todo["title"] = updated_todo.title
            todo["is_completed"] = updated_todo.is_completed
            return todo

    raise HTTPException(status_code=404, detail="Todo not found")


# -----------------------
# Delete Todo
# -----------------------

@app.delete("/delete/{todo_id}")
def delete_todo(todo_id: str):
    for index, todo in enumerate(todos):
        if todo["id"] == todo_id:
            todos.pop(index)
            return {"message": "Todo deleted successfully"}

    raise HTTPException(status_code=404, detail="Todo not found")