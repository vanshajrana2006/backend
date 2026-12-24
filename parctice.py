from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    branch: str

student = Student(
    name="Vanshaj",
    age=20,
    branch="Textile Technology"
)

print(student)