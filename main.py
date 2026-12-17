from fastapi import FastAPI, HTTPException, Depends
from schemas import TaskCreate
from database import Base, engine
import models
from sqlalchemy.orm import Session
from sqlalchemy import select
from database import get_db
from models import Task 

Base.metadata.create_all(engine)
app = FastAPI()

wel = {"greeting": "hello"}

@app.get("/")

def welcome ():
    return wel




@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    statement = select(Task)
    result = db.scalars(statement)
    tasks = result.all()
    return tasks




@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    task_dict = task.model_dump()
    new_task = Task(**task_dict)

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

@app.get("/tasks/{task_id}")
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.get(Task, task_id)

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.get(Task, task_id)

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()