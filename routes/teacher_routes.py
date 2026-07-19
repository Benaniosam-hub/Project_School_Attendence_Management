from fastapi import APIRouter, Request
from utils.auth import jwt_required, role_required
from controllers.teacher_controller import TeacherController

teacher_bp = APIRouter()
teacher_controller = TeacherController()

@teacher_bp.get("/teachers")
@jwt_required
@role_required("headmaster")
async def get_all_teachers():

    teachers = await teacher_controller.get_all_teachers()
    return {"teachers": teachers}

@teacher_bp.post("/teachers")
@role_required("headmaster")
async def add_teacher(request: Request):

    data = await request.json()

    teacher = await teacher_controller.add_teacher(
        data["teacher_name"],
        data["username"],
        data["password"],
        data["email"],
        data["phone"]
    )

    return {
        "message": "Teacher added successfully.",
        "teacher": teacher
    }, 201

@teacher_bp.put("/teachers/{teacher_id}")
@role_required("headmaster")
async def update_teacher(teacher_id: int, request: Request):

    data = await request.json()
    teacher = await teacher_controller.update_teacher(
        teacher_id,
        data["teacher_name"],
        data["username"],
        data["password"],
        data["email"],
        data["phone"]
    )

    return {
        "message": "Teacher updated successfully.",
        "teacher": teacher 
    }

@teacher_bp.delete("/teachers/{teacher_id}")
@role_required("headmaster")
async def delete_teacher(teacher_id):

    teacher = await teacher_controller.delete_teacher(teacher_id)

    return {
        "message": "Teacher deleted successfully.",
        "teacher": teacher
    }, 200