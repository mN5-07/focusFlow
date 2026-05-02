from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

from . import crud, models, schemas, engine, database

# Initialize DB and create tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="FocusFlow API", description="AI-ready task prioritization system")

@app.post("/tasks/", response_model=schemas.TaskResponse)
def create_task(task: schemas.TaskCreate, db: Session = Depends(database.get_db)):
    """
    Endpoint to add a new task. 
    Validation is handled automatically by Pydantic.
    """
    return crud.create_task(db=db, task=task)

@app.get("/tasks/prioritized", response_model=List[schemas.TaskResponse])
def get_prioritized_tasks(db: Session = Depends(database.get_db)):
    """
    The 'Magic' Endpoint: 
    1. Fetches all pending tasks from DB.
    2. Runs them through the Ranking Engine.
    3. Returns the sorted list.
    """
    tasks = crud.get_pending_tasks(db)
    if not tasks:
        return []
    
    return engine.prioritize_tasks(tasks)

@app.patch("/tasks/{task_id}/complete", response_model=schemas.TaskResponse)
def complete_task(task_id: int, db: Session = Depends(database.get_db)):
    """
    Marks a task as completed. 
    Crucial for gathering 'Success' labels for future ML training.
    """
    task = crud.complete_task(db, task_id) # Pointing to the merged function
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(database.get_db)):
    success = crud.delete_task(db, task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}


# Mount the 'static' folder to the /static URL path
app.mount("/static", StaticFiles(directory="static"), name="static")

# Serve index.html when someone visits the root URL
@app.get("/")
async def read_index():
    return FileResponse(os.path.join("static", "index.html"))

@app.get("/tasks/completed", response_model=List[schemas.TaskResponse]) # Fixed schema name and added List
def read_completed_tasks(db: Session = Depends(database.get_db)): # Added database. prefix
    # Uses the new function you just added to crud.py
    tasks = crud.get_completed_tasks(db)
    return tasks