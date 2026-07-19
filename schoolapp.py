from fastapi import FastAPI
from routes.class_routes import class_bp
from routes.teacher_routes import teacher_bp
from routes.student_routes import student_bp
from routes.attendance_routes import attendance_bp
from routes.login_routes import login_bp

app = FastAPI(title="School Attendance Management")

app.include_router(class_bp)
app.include_router(teacher_bp)
app.include_router(student_bp)
app.include_router(attendance_bp)
app.include_router(login_bp)


@app.get("/")
async def home():
    return {"message": "School Management API is running."}

