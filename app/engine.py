from datetime import datetime, timezone
from typing import List
from .models import Task

def calculate_score(task: Task) -> float:
    """
    Calculates a priority score for a single task using a linear heuristic.
    
    Formula: Score = (Urgency * 10) + (Importance * 3) - (Difficulty * 0.5)
    
    Rationale:
    - Urgency: Exponentially increases as the deadline approaches.
    - Importance: The primary driver of the score (Weight: 3.0).
    - Difficulty: Acts as a minor penalty to favor 'Quick Wins' for the MVP.
    """
    now = datetime.now(timezone.utc)
    
    # Ensure deadline is timezone-aware for accurate subtraction
    deadline = task.deadline.replace(tzinfo=timezone.utc)
    
    # Calculate days remaining (as a float)
    time_delta = (deadline - now).total_seconds() / 86400
    
    # Prevent division by zero: Floor urgency at 0.1 days (approx 2.4 hours)
    # This prevents the score from reaching infinity if a task is overdue.
    days_until = max(time_delta, 0.1)
    
    # 1. URGENCY: Inverse relationship (10 / days)
    # 1 day left = 10 pts | 5 days left = 2 pts
    urgency_score = 10 / days_until
    
    # 2. IMPORTANCE: Linear multiplier (1-5 range)
    importance_weight = task.importance * 3.0
    
    # 3. DIFFICULTY: Penalty (1-5 range)
    # We subtract this to prioritize easier tasks when importance is tied.
    difficulty_penalty = task.estimated_effort * 0.5
    
    return urgency_score + importance_weight - difficulty_penalty

def prioritize_tasks(tasks: List[Task]) -> List[Task]:
    """
    Ranks a list of tasks based on their calculated scores.
    
    Args:
        tasks: A list of SQLAlchemy Task objects from the DB.
        
    Returns:
        List[Task]: Tasks sorted from highest priority (score) to lowest.
    """
    # Sort in-place using the calculate_score function as the key
    return sorted(tasks, key=calculate_score, reverse=True)