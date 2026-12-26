
from fastapi import APIRouter, Depends, status

from app.dependencies.database import get_database

from app.schemas.user_schema import (
    UserRegister,
    UserLogin
)

from app.controllers.auth_controller import (
    register_controller,
    login_controller,
    get_me_controller
)
from app.dependencies.auth import get_current_user

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)


# ==========================================
# 1. REGISTER API
# ==========================================

@router.post(
    "/register",
    status_code=status.HTTP_201_CREATED
)
async def register(
    user_data: UserRegister,
    db=Depends(get_database)
):

    return await register_controller(
        db,
        user_data
    )


# ==========================================
# 2. LOGIN API
# ==========================================

@router.post("/login")
async def login(
    login_data: UserLogin,
    db=Depends(get_database)
):

    return await login_controller(
        db,
        login_data
    )

# ==========================================
# 3. GET CURRENT USER API
# ==========================================

@router.get("/me")
async def get_me(
    current_user=Depends(get_current_user)
):

    return await get_me_controller(
        current_user
    )