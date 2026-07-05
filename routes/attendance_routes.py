from flask import Blueprint, request, g

from controllers.attendance_controller import AttendanceController

from utils.auth import role_required


attendance_bp = Blueprint(
    "attendance_bp",
    __name__
)

attendance_controller = AttendanceController()


@attendance_bp.route(
    "/attendance",
    methods=["GET"]
)
@role_required("teacher", "headmaster")
def get_all_attendance():

    attendance = attendance_controller.get_all_attendance(
        g.user["teacher_id"],
        g.user["role"]
    )

    return {
        "attendance": attendance
    }

@attendance_bp.route(
    "/attendance",
    methods=["POST"]
)
@role_required("teacher", "headmaster")

def add_attendance():

    data = request.get_json()

    teacher_id = g.user["teacher_id"]

    attendance = attendance_controller.add_attendance(
        data["student_id"],
        teacher_id,
        data["attendance_date"],
        data["session"],
        data["status"],
        data.get("remarks")
    )

    if "error" in attendance:
        return attendance, 403

    return {
        "message": "Attendance marked successfully.",
        "attendance": attendance
    }, 201


@attendance_bp.route(
    "/attendance/<attendance_id>",
    methods=["PUT"]
)
@role_required("headmaster")
def update_attendance(attendance_id):

    data = request.get_json()

    attendance = attendance_controller.update_attendance(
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


@attendance_bp.route(
    "/attendance/<attendance_id>",
    methods= ["DELETE"]
)
@role_required("headmaster")
def delete_attendance(attendance_id):

    attendance = attendance_controller.delete_attendance(
        attendance_id
    )

    return {
        "message": "Attendance deleted successfully.",
        "attendance": attendance
    }, 200
