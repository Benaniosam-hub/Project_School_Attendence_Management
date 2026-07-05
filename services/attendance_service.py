from repositories.attendance_repository import AttendanceRepository


class AttendanceService:

    def __init__(self):
        self.attendance_repository = AttendanceRepository()

    def get_all_attendance(self,teacher_id,role):
        if role == "headmaster":
            return self.attendance_repository.get_all_attendance()

        return self.attendance_repository.get_all_attendance(
            teacher_id
        )
    
    def add_attendance(
            self,
            student_id,
            teacher_id,
            attendance_date,
            session,
            status,
            remarks
    ):
        teacher_class = self.attendance_repository.get_teacher_class(teacher_id)

        if teacher_class is None:
            return {
                "error": "Teacher class not found."
            }
        
        student_class = self.attendance_repository.get_student_class(student_id)

        if student_class is None:
            return {
                "error": "Student not found."
            }
        
        if teacher_class["class_id"] != student_class["class_id"]:
            return {
                "error": "Teacher can only mark attendance for students in your own class."
            }

        return self.attendance_repository.add_attendance(
            student_id,
            teacher_id,
            attendance_date,
            session,
            status,
            remarks
        )
    
    def update_attendance(
            self,
            attendance_id,
            student_id,
            teacher_id,
            attendance_date,
            session,
            status,
            remarks
    ):
        return self.attendance_repository.update_attendance(
            attendance_id,
            student_id,
            teacher_id,
            attendance_date,
            session,
            status,
            remarks
        )
    
    def delete_attendance(
            self,
            attendance_id
    ):
        return self.attendance_repository.delete_attendance(
            attendance_id
        )