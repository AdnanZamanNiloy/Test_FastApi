from typing_extensions import Annotated
from fastapi import APIRouter, Depends, HTTPException, Path, status
'''
Depends → part of FastAPI dependency injection system. It allows you to automatically provide 
dependencies (like DB connections) to your routes.
'''
from pydantic import BaseModel, Field

from sqlalchemy.orm import Session
from database import SessionLocal
import models

# FastAPI routerlication instance
router = APIRouter()




# Pydantic model for request validation
class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=250)
    priority: int = Field(gt=0, lt=6)
    completed: bool




# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db # Provide a database session to the caller
    finally:
        db.close()

# Type alias for DB session dependency
db_dependency = Annotated[Session, Depends(get_db)]


#API for getting all todos
@router.get("/")
def read_all(db: db_dependency):
    todos = db.query(models.Todo).all()
    return todos


#API for getting a todo by ID
@router.get("/todo/{todo_id}",status_code=status.HTTP_200_OK)
def read_todo(db: db_dependency,todo_id:int=Path(gt=0)):
    todo_model= db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo_model


#API for creating a new todo
@router.post("/todo/",status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate, db: db_dependency):
    todo_model = models.Todo(**todo.model_dump()) # Unpack the Pydantic model into the SQLAlchemy model
    db.add(todo_model)
    db.commit()


#API for updating a todo by ID
@router.put("/todo/{todo_id}",status_code=status.HTTP_200_OK)
def update_todo(todo_request: TodoCreate, db: db_dependency, todo_id: int = Path(gt=0)):
    todo_model= db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    todo_model.title= todo_request.title
    todo_model.description= todo_request.description
    todo_model.priority= todo_request.priority
    todo_model.completed= todo_request.completed
    db.commit()
    return todo_model 


#API for deleting a todo by ID
@router.delete("/todo/{todo_id}",status_code=status.HTTP_200_OK)
def delete_todo(db:db_dependency,todo_id:int=Path(gt=0)):
    todo_model= db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo_model)
    db.commit()
    return {"detail":"Todo deleted successfully"}