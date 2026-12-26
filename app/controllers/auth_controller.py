
from app.services.auth_service import (
    register_user,
    login_user
)


# ==========================================
# 1. REGISTER CONTROLLER
# ==========================================

async def register_controller(db, user_data):

    user = await register_user(
        db,
        user_data
    )

    return {
        "success": True,
        "message": "Register successfully",
        "data": user
    }


# ==========================================
# 2. LOGIN CONTROLLER
# ==========================================

async def login_controller(db, login_data):

    result = await login_user(
        db,
        login_data
    )

    return {
        "success": True,
        "message": "Login successfully",
        "data": result
    }

# ==========================================
# 3. GET CURRENT USER CONTROLLER
# ==========================================

async def get_me_controller(current_user):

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
            "createdAt": current_user["createdAt"]
        }
    }