from datetime import datetime, timedelta, timezone
from app.engine import calculate_score, prioritize_tasks
from app.models import Task

def test_urgency_trumps_low_importance():
    """
    Verify that a task due very soon ranks higher than an 
    important task due much later.
    """
    now = datetime.now(timezone.utc)
    
    # Due in 2 hours, Low Importance
    urgent_task = Task(
        deadline=now + timedelta(hours=2),
        importance=1,
        estimated_effort=1
    )
    
    # Due in 5 days, High Importance
    important_task = Task(
        deadline=now + timedelta(days=5),
        importance=5,
        estimated_effort=1
    )
    
    assert calculate_score(urgent_task) > calculate_score(important_task)

def test_effort_is_tie_breaker():
    """
    Verify that if urgency and importance are equal, 
    the easier task ranks higher.
    """
    now = datetime.now(timezone.utc)
    deadline = now + timedelta(days=1)
    
    easy_task = Task(deadline=deadline, importance=3, estimated_effort=1)
    hard_task = Task(deadline=deadline, importance=3, estimated_effort=5)
    
    assert calculate_score(easy_task) > calculate_score(hard_task)