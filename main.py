from fastapi import FastAPI , HTTPException , status
from pydantic import BaseModel , Field
from typing import Optional ,  List
from uuid import uuid4 , UUID

class TodoBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=1000)
    description: Optional[str] = Field(None, max_length=500)
    completed: bool = False
    priority: Optional[str] = Field("medium", pattern="^(Low|medium|high)$")

class TodoCreate(TodoBase):
    pass    

class TodoUpdate(TodoBase):
    title: Optional[str] = Field(None, min_length=1, max_length=1000) 
    description : Optional[str] = Field(None, max_length=500)   
    completed : Optional[bool] = None
    priority : Optional[str] = Field(None, pattern="^(Low|medium|high)$")

class Todo(TodoBase):
    id: UUID = Field(default_factory=uuid4)
    created_at: datetime 
    updated_at: datetime


    class Config:
        json_sechema_extra = {
            "example": {
                    "id": "123e4567-e89b-12d3-a456-426614174000",
                    "title": "Buy groceries",
                    "description": "Milk, Cheese, Pizza, Fruit, Tylenol, etc.",
                    "completed": False,
                    "priority": "medium",
                    "created_at": "2023-06-01T12:00:00.000Z",
                    "updated_at": "2023-06-01T12:00:00.000Z"
            }   
        }


app = FastAPI(
    title="Todo List API",
    description="A simple Todo List API using CRUD operations",
    version="1.0.0"
)

@app.get("/", tags=["Root"])
asyc def root():
    """ Welcome endpoint """
    return{
        "message": "Welcome to the Todo List API",
        "docs": "/docs",
        "total_todos": len(todos_db)
    }


@app.post("/todos", response_model=Todo, status_code=status.HTTP_201_CREATED, tags=["Todos"])
async def create_todo(todo: TodoCreate):  
    """ Create a new todo """
    todo_id = uuid4()
    now  