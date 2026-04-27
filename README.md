# focusFlow

Starting a project with a "logic-first" approach is the smartest move you can make. By building the **Basic Logic MVP** before jumping into ML, you establish a baseline performance (a "heuristic") that your future model will eventually have to beat.

Here is how to build your MVP, the rationale behind the architecture, and the resources to get it done.

---

## 1. The Architecture: Why These Blocks?

In an ML-adjacent project, your goal for the MVP is **clean data collection**. If your data is messy now, your V1 model will be useless later.

### Backend: Python (FastAPI)
* **Rationale:** FastAPI is high-performance and handles asynchronous tasks well. More importantly, it automatically generates **Pydantic schemas**, which ensures that the task data (dates, integers, strings) is validated before it hits your database.
* **ML Ready:** Python is the lingua franca of AI. When you move to V1, you won't have to switch languages to integrate Scikit-learn or PyTorch.

### Database: SQLite
* **Rationale:** Do not over-engineer with Postgres yet. SQLite is a single file that requires zero configuration. It’s perfect for an MVP but uses standard SQL, meaning you can migrate to Postgres in minutes later.

### The Algorithm: The Scoring Function
* **Rationale:** Using $Score = Urgency + Importance - Effort$ creates a "Linear Baseline." 
    * **Urgency:** High values push tasks up as deadlines approach.
    * **Importance:** Acts as a multiplier for high-impact work.
    * **Effort:** Acts as a "penalty." If two tasks are equal, the easier one should usually come first to build momentum.

---

## 2. Step-by-Step Implementation Guide

### Phase A: The Data Model
Define exactly what a "Task" looks like. You need specific fields now to track "ignored" tasks later.
* **Fields:** `id`, `title`, `deadline`, `importance (1-5)`, `estimated_hours`, `created_at`, `status (pending/completed/archived)`.

### Phase B: The Ranking Engine
Create a utility function in Python that pulls all "pending" tasks and applies your logic.
```python
def calculate_score(task):
    days_until = (task.deadline - datetime.now()).days
    # Example logic: inverse of days remaining
    urgency = 10 / (days_until if days_until > 0 else 0.5) 
    return urgency + task.importance - task.estimated_hours
```

### Phase C: The API Endpoints
You only need four routes for the MVP:
1.  `POST /tasks`: Create a task.
2.  `GET /tasks`: View the list (sorted by your score).
3.  `PUT /tasks/{id}`: Mark as completed (this is your future "label" for ML).
4.  `DELETE /tasks/{id}`: Mark as ignored (this is your other "label").

---

## 3. Learning Resources

### FastAPI & Backend
* **[FastAPI Official Tutorial](https://fastapi.tiangolo.com/tutorial/):** Focus on "Path Parameters" and "Body." It’s the best-documented framework in existence.
* **[SQLAlchemy (via FastAPI)](https://fastapi.tiangolo.com/tutorial/sql-databases/):** This will teach you how to talk to your SQLite database using Python objects.

### Task Management Theory
* **[The Eisenhower Matrix](https://todoist.com/productivity-methods/eisenhower-matrix):** This is the "Importance vs. Urgency" philosophy your algorithm is based on.
* **[The 1-3-5 Rule](https://www.themuse.com/advice/a-better-way-to-prioritize-the-135-rule):** Good for refining your "Effort" scoring logic.

### Preparing for ML (The "V1" Bridge)
* **[Scikit-Learn Linear Regression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html):** When you reach V1, start here. You will use your MVP data to see if you can predict "Time to Completion" based on your input features.

---

## Pro-Tip for the "V1" Transition
When building the MVP, add a hidden column called `rank_at_creation`. 
When you eventually move to ML, you’ll want to know: *"Did the user complete the task I put at #1, or did they skip to #5?"* That "skip" is the golden data point your model will need to learn their true preferences.

Would you like a sample Python schema to get the database started?