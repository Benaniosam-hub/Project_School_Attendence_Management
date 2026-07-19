from fastapi import APIRouter, Request, HTTPException, status
from controllers.attendance_controller import AttendanceController
from utils.auth import role_required

attendance_bp = APIRouter()
attendance_controller = AttendanceController()

@attendance_bp.get("/attendance")
@role_required("teacher", "headmaster")
async def get_all_attendance(request: Request):
    user = request.state.user
    attendance = await attendance_controller.get_all_attendance(
        user["teacher_id"],
        user["role"]
    )

    return {
        "attendance": attendance
    }

@attendance_bp.post("/attendance")
@role_required("teacher", "headmaster")

async def add_attendance(request: Request):

    data = await request.json()
    user = request.state.user
    teacher_id = user["teacher_id"]

    attendance = await attendance_controller.add_attendance(
        data["student_id"],
        teacher_id,
        data["attendance_date"],
        data["session"],
        data["status"],
        data.get("remarks")
    )

    if isinstance(attendance,dict) and "error" in attendance:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=attendance["error"]
        )

    return {
        "message": "Attendance marked successfully.",
        "attendance": attendance
    }, 201


@attendance_bp.put("/attendance/{attendance_id}")
@role_required("headmaster")
async def update_attendance(attendance_id: int, request: Request):
    data = await request.json()

    attendance = await attendance_controller.update_attendance(
        attendance_id,
        data["student_id"],
        data["teacher_id"],
        data["attendance_date"],
        data["session"],
        data["status"],
        data.get("remarks")
    )

    return {
        "message": "Attendance updated successfully.",
        "attendance": attendance
    }


@attendance_bp.delete("/attendance/{attendance_id}")
@role_required("headmaster")
async def delete_attendance(attendance_id: int):

    attendance = await attendance_controller.delete_attendance(attendance_id)

    return {
        "message": "Attendance deleted successfully.",
        "attendance": attendance
    }, 200
