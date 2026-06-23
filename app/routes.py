from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas import TodoCreate, TodoUpdate
import app.crud as crud

router = APIRouter()

# DB connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CREATE
@router.post("/todos")
def create(todo: TodoCreate, db: Session = Depends(get_db)):
    return crud.create_todo(db, todo.title)

# READ
@router.get("/todos")
def read(db: Session = Depends(get_db)):
    return crud.get_todos(db)

# UPDATE
@router.put("/todos/{todo_id}")
def update(todo_id: int, todo: TodoUpdate, db: Session = Depends(get_db)):
    return crud.update_todo(db, todo_id, todo.completed)

# DELETE
@router.delete("/todos/{todo_id}")
def delete(todo_id: int, db: Session = Depends(get_db)):
    return crud.delete_todo(db, todo_id)