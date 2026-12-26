
from app.services.user_service import (
    get_users,
    get_user_by_id,
    update_user_status
)
from bson import ObjectId
from fastapi.encoders import jsonable_encoder

def serialize_response(data):

    return jsonable_encoder(
        data,
        custom_encoder={
            ObjectId: str
        }
    )
# ==========================================
# 1. GET ALL USERS
# ==========================================

async def get_users_controller(
    db,
    page,
    limit,
    keyword,
    role,
    is_active
):

    result = await get_users(
        db=db,
        page=page,
        limit=limit,
        keyword=keyword,
        role=role,
        is_active=is_active
    )

    return {
    "success": True,
    "message": "Get users successfully",
    "data": serialize_response(result["users"]),
    "pagination": result["pagination"]
}


# ==========================================
# 2. GET USER BY ID
# ==========================================

async def get_user_by_id_controller(db, user_id):

    user = await get_user_by_id(
        db,
        user_id
    )

    return {
    "success": True,
    "message": "Get user successfully",
    "data": serialize_response(user)
}


# ==========================================
# 3. UPDATE USER STATUS
# ==========================================

async def update_user_status_controller(
    db,
    user_id,
    is_active,
    current_user
):

    result = await update_user_status(
        db=db,
        user_id=user_id,
        is_active=is_active,
        current_user=current_user
    )

    return {
    "success": True,
    "message": "Update user status successfully",
    "data": serialize_response(result["user"]),
    "action": result["action"]
}


# ==========================================
# 4. GET MY PROFILE
# ==========================================

async def get_my_profile_controller(current_user):

    return {
        "success": True,
        "message": "Get user profile successfully",
        "data": {
            "id": str(current_user["_id"]),
            "fullName": current_user["fullName"],
            "email": current_user["email"],
            "phone": current_user.get("phone", ""),
            "role": current_user["role"],
            "isActive": current_user.get("isActive", True),
            "addresses": current_user.get("addresses", []),
            "createdAt": current_user["createdAt"],
            "updatedAt": current_user.get("updatedAt")
        }
    }
