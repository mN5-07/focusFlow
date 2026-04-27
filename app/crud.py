from sqlalchemy.orm import Session
from . import models, schemas

def create_task(db: Session, task: schemas.TaskCreate):
    """
    Creates a new task record in the database.
    
    Args:
        db: The active SQLAlchemy database session.
        task: The validated data from the Pydantic schema.
        
    Returns:
        The newly created SQLAlchemy Task object including its DB-assigned ID.
    """
    db_task = models.Task(
        title=task.title,
        deadline=task.deadline,
        importance=task.importance,
        estimated_effort=task.estimated_effort
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def get_pending_tasks(db: Session):
    """
    Retrieves all tasks that have not yet been marked as completed.
    Used by the Ranking Engine to generate the 'Do Next' list.
    """
    return db.query(models.Task).filter(models.Task.is_completed == False).all()

def mark_task_complete(db: Session, task_id: int):
    """
    Marks a specific task as completed in the database.
    
    Args:
        db: The active SQLAlchemy database session.
        task_id: The unique identifier of the task to be marked complete.
        
    Returns:
        The updated Task object if found, else None.
    """
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if db_task:
        db_task.is_completed = True
        db.commit()
        db.refresh(db_task)
    return db_task


def delete_task(db: Session, task_id: int):
    """
    Deletes a specific task from the database.
    
    Args:
        db: The active SQLAlchemy database session.
        task_id: The unique identifier of the task to be deleted.
        
    Returns:
        The deleted Task object if found, else None.
    """
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if db_task:
        db.delete(db_task)
        db.commit()
        return True # Explicitly return True
    return False
