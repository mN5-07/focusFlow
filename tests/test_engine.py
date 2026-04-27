from app.engine import calculate_score
from app.models import Task
from datetime import datetime, timedelta

def test_priority_logic():
    # Create a task due tomorrow vs a task due in 10 days
    urgent_task = Task(
        deadline=datetime.now() + timedelta(days=1),
        importance=5,
        estimated_effort=1
    )
    lazy_task = Task(
        deadline=datetime.now() + timedelta(days=10),
        importance=1,
        estimated_effort=5
    )
    
    urgent_score = calculate_score(urgent_task)
    lazy_score = calculate_score(lazy_task)
    
    # Assert that the urgent task ranks higher
    assert urgent_score > lazy_score