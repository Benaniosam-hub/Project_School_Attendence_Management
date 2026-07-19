from fastapi import APIRouter, Request, HTTPException, status
from controllers.teacher_controller import TeacherController

login_bp = APIRouter()
teacher_controller = TeacherController()

@login_bp.post("/login")
async def login(request: Request):

    data = await request.json()

    teacher = await teacher_controller.login_teacher(
        username = data.get("username"),
        password = data.get("password")
    )

    if teacher is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password."
        )
    
    return {
        "message": "Login successful.",
        "teacher": teacher
    }, 200