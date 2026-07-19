from fastapi import APIRouter, Request
from controllers.class_controller import ClassController
from utils.auth import role_required

class_bp = APIRouter("class_bp", __name__)

class_controller = ClassController()

@class_bp.get("/classes")
@role_required("teacher", "headmaster")
async def get_all_classes():

    classes = await class_controller.get_all_classes()

    return {"classes": classes}

@class_bp.post("/classes")
@role_required("headmaster")
async def add_class(request: Request):

    data = await request.json()

    new_class = await class_controller.add_class(
        data["class_name"],
        data["teacher_id"]
    )

    return {
        "message": "Class added successfully.",
        "class": new_class
    }, 201


@class_bp.put("/classes/{class_id}")
@role_required("headmaster")
async def update_class(class_id: int, request: Request):

    data = await request.json()

    update_class = await class_controller.update_class(
        class_id,
        data["class_name"],
        data["teacher_id"]
    )

    return {
        "message": "Class updated successfully.",
        "class": update_class
    }

@class_bp.delete("/classes/{class_id}")
@role_required("headmaster")
async def delete_class(class_id: int):

    deleted_class = await class_controller.delete_class(
        class_id
    )

    return {
        "message": "Class deleted successfully.",
        "class": deleted_class

    }, 200