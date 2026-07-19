from fastapi import Request, APIRouter
from controllers.student_controller import StudentController
from utils.auth import jwt_required, role_required

student_bp = APIRouter()
student_controller = StudentController()

@student_bp.get("/students")
@role_required("teacher", "headmaster")
async def get_all_students():

    students = await student_controller.get_all_students()
    return {"students": students}

@student_bp.post("/students")
@role_required("headmaster")
async def add_student(request: Request):

    data = await request.json()

    student = await student_controller.add_student(
        data["student_name"],
        data["gender"],
        data["date_of_birth"],
        data["class_id"]
    )

    return {
        "message": "Student added successfully.",
        "student": student
    }, 201

@student_bp.put("/students/{student_id}")
@role_required("headmaster")
async def update_student(student_id: int, request: Request):

    data = await request.json()

    student = await student_controller.update_student(
        student_id,
        data["student_name"],
        data["gender"],
        data["date_of_birth"],
        data["class_id"]
    )

    return {
        "message": "Student updated successfully.",
        "student": student
    }

@student_bp.delete("/students/{student_id}")
@role_required("headmaster")
async def delete_student(student_id: int):

    student = await student_controller.delete_student(student_id)

    return {
        "message": "Student deleted successfully.",
        "student": student
    }
