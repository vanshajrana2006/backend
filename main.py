
from fastapi import FastAPI
import json
from pathlib import Path
from fastapi import HTTPException

app = FastAPI()

# Get the directory where main.py is located
BASE_DIR = Path(__file__).resolve().parent


# GET request - Home endpoint
@app.get("/")
def greet():
    return {"message": "Hello Mr Vanshaj"}


# Function to read data from JSON file
def get_data():
    with open(BASE_DIR / "dataset.json", "r") as file:
        data = json.load(file)
    return data


# GET request - Student endpoint
@app.get("/student")
def student():
    return get_data()
@app.get("/student/{student_id}")
def get_id(student_id: int):

    data = get_data()

    for student in data:
        if student["id"] == student_id:
            return student

    raise HTTPException(status_code=404, detail="Student not found")