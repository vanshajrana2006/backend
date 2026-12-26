
from fastapi import FastAPI, HTTPException, Path
import json
from pathlib import Path as FilePath

app = FastAPI()

# Get directory where main.py is located
BASE_DIR = FilePath(__file__).resolve().parent


# Function to read data from JSON file
def get_data():
    with open(BASE_DIR / "dataset.json", "r") as file:
        data = json.load(file)
    return data


# GET - Home endpoint
@app.get("/")
def greet():
    return {"message": "Hello Mr Vanshaj"}


# GET - All students
@app.get("/student")
def student():
    return get_data()


# GET - Student by ID
@app.get("/student/{student_id}")
def get_id(
    student_id: int = Path(
        ...,
        description="ID is required to proceed"
    )
):
    data = get_data()

    for student in data:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
    
@app.get("/filter")
def filter_branch(branch: str):
    data = get_data()

    result = []

    for student in data:
        if student["branch"].lower() == branch.lower():
            result.append(student)
    return result
Sort_fields=["age","year","cgpa"]
Sort_order=["asc","desc"]
@app.get('/sort')
def sort_students(sort_by:str,order:str):
   if sort_by not in Sort_fields:
       raise HTTPException(status_code=404,detail="invalid sort parameters")
   if order not in Sort_order:
       raise HTTPException(status_code=404,detail="invalid order parameters")
   data=get_data()
   reverse=True if order=="desc" else False
   sorted_data=sorted(
       data,
       key=lambda student:student[sort_by],
       reverse=reverse
   )
   return sorted_data
       
