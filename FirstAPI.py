from fastapi import FastAPI
from pydantic import BaseModel, Field, model_validator

app = FastAPI()

class Student(BaseModel):
    student_id : int
    student_name : str =Field(...,max_length=100)
    student_education : str
    student_age : int =Field(..., gt=0,lt=25)


class CreateStudent(BaseModel):
    student_name : str = Field(...,max_length=100)
    student_education : str
    student_age : int = Field(...,gt=0,lt=25)

    @model_validator(mode="after")
    def validate_age_with_education(cls, values):
        if values.student_education == 'Btech' and values.student_age <= 20:
            raise ValueError('The student with this age cannot be studying Btech')
        return values

Students = [
    {
        "student_id":1,
        "student_name":"Gireesh",
        "student_education":"Btech",
        "student_age":21
    },
    {
        "student_id":2,
        "student_name":"Suresh",
        "student_education":"School",
        "student_age":14
    },
    {
        "student_id":3,
        "student_name":"Micheal",
        "student_education":"Intermediate",
        "student_age":18
    }
]

@app.get("/students/{student_id}",response_model=Student)
async def get_student(student_id: int):
    for student in Students:
        if student["student_id"] == student_id:
            return student
        
@app.post("/students/")
async def add_student(student : CreateStudent):
    student_id = max(s["student_id"] for s in Students)+1 if Students else 1

    new_student = {
        "student_id" : student_id,
        "student_name" : student.student_name,
        "student_education" : student.student_education,
        "student_age" : student.student_age
    }

    Students.append(new_student)

    return {"message": "the student details have been successfully added", "details":new_student}