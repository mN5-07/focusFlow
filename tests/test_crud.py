from datetime import datetime, timedelta
from app import crud, schemas

def test_create_and_get_task(db_session):
    # 1. Prepare dummy data using our Pydantic schema
    task_data = schemas.TaskCreate(
        title="Test Task",
        deadline=datetime.now() + timedelta(days=1),
        importance=4,
        # input should be valid integer, testing fails with float, so we use 2 instead of 2.5
        estimated_effort=2
    )

    # 2. Call the CRUD function
    created_task = crud.create_task(db=db_session, task=task_data)

    # 3. Assertions
    assert created_task.id is not None
    assert created_task.title == "Test Task"
    
    # 4. Verify it can be retrieved
    pending = crud.get_pending_tasks(db_session)
    assert len(pending) == 1
    assert pending[0].title == "Test Task"