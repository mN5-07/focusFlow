from app import crud, schemas, models
from datetime import datetime, timedelta, timezone

def test_task_completion_lifecycle(db_session):
    # 1. Create a task
    task_in = schemas.TaskCreate(
        title="Lifecycle Task",
        deadline=datetime.now(timezone.utc) + timedelta(days=1),
        importance=3,
        estimated_effort=2
    )
    db_task = crud.create_task(db_session, task_in)
    task_id = db_task.id

    # 2. Verify it shows up in pending
    pending = crud.get_pending_tasks(db_session)
    assert any(t.id == task_id for t in pending)

    # 3. Mark it complete
    crud.mark_task_complete(db_session, task_id)

    # 4. Verify it's NO LONGER in pending
    updated_pending = crud.get_pending_tasks(db_session)
    assert not any(t.id == task_id for t in updated_pending)

    # 5. Verify it still exists in the DB (for future ML training data)
    full_task = db_session.query(models.Task).filter(models.Task.id == task_id).first()
    assert full_task.is_completed is True

def test_task_deletion(db_session):
    # 1. Create a task
    task_in = schemas.TaskCreate(title="Delete Me", deadline="2026-05-01T12:00:00")
    db_task = crud.create_task(db_session, task_in)
    
    # 2. Delete it
    success = crud.delete_task(db_session, db_task.id)
    assert success is True
    
    # 3. Verify it's gone from the database entirely
    result = db_session.query(models.Task).filter(models.Task.id == db_task.id).first()
    assert result is None