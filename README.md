
# FocusFlow: Data Layer (Phase 1)

FocusFlow is an task prioritization system designed to move beyond static to-do lists. Phase 1 establishes the foundational data infrastructure, utilizing a strict validation-first approach to ensure high-quality data collection for future predictive modeling.

## Project Philosophy
The primary goal of this phase is to build a "Clean Pipe" for task data. By enforcing strict data types and ranges at the point of entry, we ensure that the historical logs used to train future iterations are free from noise and structural inconsistencies.

## Technical Stack
* **Language:** Python 3.12+
* **API Framework:** FastAPI
* **Database:** SQLite (chosen for portability and zero-configuration during MVP development)
* **ORM:** SQLAlchemy 2.0 (for object-relational mapping)
* **Validation:** Pydantic V2 (to enforce data integrity)

## Data Schema and Logic
The system models a "Task" not just as a string, but as a set of features that can be quantified.

### Core Attributes
* **Title:** The descriptive name of the task.
* **Deadline:** A UTC-aware timestamp used to calculate urgency.
* **Importance:** A subjective rating from 1 to 5.
* **Estimated Effort:** A rating from 1 to 5 representing the cognitive difficulty or "mental tax" required to complete the task.



### Metadata (ML Readiness)
* **Created At:** Captured automatically to measure lead time (the duration a task remains in the queue).
* **Is Completed:** A boolean flag that serves as the "target variable" for future completion-probability models.

## Directory Structure
The project follows a modular design to separate database management from application logic:

* `app/models.py`: Defines the SQLAlchemy database structure.
* `app/schemas.py`: Contains the Pydantic models used for request validation and response serialization.
* `app/database.py`: Handles the engine connection and session management for SQLite.
* `app/crud.py`: Contains the logic for creating and retrieving task records.

## Installation and Testing
To verify the data layer, follow these steps:

1. **Install Dependencies**
   ```bash
   pip install fastapi uvicorn sqlalchemy pydantic pytest
   ```

2. **Run Data Layer Tests**
   Isolation testing is used to verify the database and validation logic without triggering the ranking engine.
   ```bash
   python -m pytest tests/test_crud.py
   ```

3. **Database Generation**
   The SQLite database is automatically generated upon the first successful run of the application or the test suite, ensuring a "plug-and-play" experience for new developers.

## Future Roadmap
The data collected during Phase 1 will be used to calibrate the heuristic scoring engine in Phase 2. Eventually, this historical data will be used to train a binary classifier to predict the likelihood of task completion based on the current user context.