from fastapi import FastAPI
from .database import engine, Base

# This line creates the tables in your tasks.db file
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FocusFlow")

@app.get("/")
def read_root():
    return {"message": "FocusFlow API is running"}